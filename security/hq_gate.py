"""Reference authorization gate. Not a deployed proxy; trusted server only."""
import hashlib
import hmac
import json
import secrets
import sqlite3
import time
from contextlib import closing

ROLES = {"HQ-000", "HQ-001", "HQ-002", "HQ-003", "HQ-004"}
SAFE = {"read", "query", "create_draft", "comment"}
RESTRICTED = {"delete", "deploy", "pay", "overwrite", "move", "share", "publish", "send", "merge"}
# Logical scopes must be mapped to fixed provider resources by the trusted adapter.
SCOPES = {"review", "reports", "draft_repo"}
def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False)
def digest(value):
    return hashlib.sha256(canonical(value).encode()).hexdigest()

class Gate:
    def __init__(self, db, credentials, clock=time.time):
        if set(credentials) != ROLES or any(not isinstance(v,str) or len(v)<32 for v in credentials.values()) or len(set(credentials.values())) != len(ROLES):
            raise ValueError("unique strong credentials required")
        self.db, self.clock = db, clock
        self.credentials = {k: hashlib.sha256(v.encode()).digest() for k,v in credentials.items()}
        with closing(self.connect()) as c:
            c.executescript("""CREATE TABLE IF NOT EXISTS approvals(id TEXT PRIMARY KEY, actor TEXT, request_hash TEXT, expires REAL, used INTEGER DEFAULT 0);
            CREATE TABLE IF NOT EXISTS executions(id TEXT PRIMARY KEY, actor TEXT, request_hash TEXT, at REAL);
            CREATE TABLE IF NOT EXISTS audit(seq INTEGER PRIMARY KEY, actor TEXT, event TEXT, ref TEXT, at REAL);""")
    def connect(self):
        return sqlite3.connect(self.db, timeout=10, isolation_level=None)
    def authenticate(self, token):
        if not isinstance(token,str): raise PermissionError("authentication")
        d=hashlib.sha256(token.encode()).digest()
        for actor, expected in self.credentials.items():
            if hmac.compare_digest(d,expected): return actor
        raise PermissionError("authentication")
    def validate(self, request):
        if not isinstance(request,dict) or set(request)!={"action","scope","target","payload_hash","request_id"}: raise PermissionError("invalid request")
        if any(not isinstance(v,str) or not v or len(v)>512 for v in request.values()): raise PermissionError("invalid fields")
        if request["action"] not in SAFE|RESTRICTED or request["scope"] not in SCOPES: raise PermissionError("unknown action or scope")
        if len(request["payload_hash"])!=64 or any(x not in "0123456789abcdef" for x in request["payload_hash"]): raise PermissionError("invalid payload hash")
    def approve(self, owner_token, actor, request, ttl=300):
        if self.authenticate(owner_token)!="HQ-000" or actor not in ROLES-{"HQ-000"}: raise PermissionError("owner only")
        self.validate(request)
        if request["action"] not in RESTRICTED or not isinstance(ttl,int) or not 1<=ttl<=900: raise PermissionError("invalid approval")
        ref=secrets.token_urlsafe(24)
        with closing(self.connect()) as c:
            c.execute("BEGIN IMMEDIATE")
            c.execute("INSERT INTO approvals(id,actor,request_hash,expires) VALUES(?,?,?,?)",(ref,actor,digest(request),self.clock()+ttl))
            c.execute("INSERT INTO audit(actor,event,ref,at) VALUES(?,?,?,?)",("HQ-000","approve",ref,self.clock()))
            c.commit()
        return ref
    def authorize(self, token, request, approval=None):
        actor=self.authenticate(token)
        self.validate(request)
        # Observer can read and comment, but cannot create or perform restricted actions.
        if actor=="HQ-004" and request["action"] not in {"read","query","comment"}: raise PermissionError("observer scope")
        with closing(self.connect()) as c:
            c.execute("BEGIN IMMEDIATE")
            if c.execute("SELECT 1 FROM executions WHERE id=?",(request["request_id"],)).fetchone(): raise PermissionError("duplicate request")
            if request["action"] in RESTRICTED:
                updated=c.execute("UPDATE approvals SET used=1 WHERE id=? AND actor=? AND request_hash=? AND expires>? AND used=0",(approval,actor,digest(request),self.clock()))
                if updated.rowcount!=1: raise PermissionError("approval required or invalid")
            c.execute("INSERT INTO executions VALUES(?,?,?,?)",(request["request_id"],actor,digest(request),self.clock()))
            c.execute("INSERT INTO audit(actor,event,ref,at) VALUES(?,?,?,?)",(actor,"authorized",request["request_id"],self.clock()))
            c.commit()
        return {"actor":actor,"request_id":request["request_id"],"status":"authorized_not_executed"}
