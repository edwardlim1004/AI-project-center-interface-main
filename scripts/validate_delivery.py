"""Validate approval-request delivery manifest; no secrets, no network."""
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit

REQUIRED={"task_id","title","author_ai","reviewer_ai","result_url","pull_request_url","ci_url","approval_url","commit_sha","review_status","summary","limitations"}
IDENT=re.compile(r"^[A-Z][A-Z0-9_-]{2,50}$")
SHA=re.compile(r"^[0-9a-f]{40}$")
def validate(d):
    if not isinstance(d,dict) or not REQUIRED.issubset(d):
        raise ValueError("Missing required delivery metadata")
    if any(not isinstance(d[k],str) or not d[k].strip() for k in REQUIRED):
        raise ValueError("Delivery fields must be non-empty strings")
    if not IDENT.fullmatch(d["task_id"]) or not SHA.fullmatch(d["commit_sha"]):
        raise ValueError("Invalid task id or immutable SHA")
    if d["review_status"]!="REVIEW_PASSED" or d["author_ai"]==d["reviewer_ai"]:
        raise ValueError("Independent review must pass")
    if d["author_ai"] not in {"Claude","Gemini","ChatGPT"} or d["reviewer_ai"] not in {"Claude","Gemini","ChatGPT","Edward"}:
        raise ValueError("Unknown author/reviewer")
    for key in ("result_url","pull_request_url","ci_url","approval_url"):
        u=urlsplit(d[key])
        if u.scheme!="https" or not u.hostname or u.username or u.password or u.query or u.fragment:
            raise ValueError("Unsafe URL")
        if key=="result_url" and u.hostname not in {"drive.google.com","docs.google.com","github.com"}:
            raise ValueError("Unknown result host")
        if key!="result_url" and (u.hostname!="github.com" or not u.path.startswith("/edwardlim1004/")):
            raise ValueError("Approval evidence must use owned GitHub repo")
    if len(d["summary"])>1200 or len(d["limitations"])>1200:
        raise ValueError("Too long")
    if any(ord(c)<32 for k in ("task_id","title","summary","limitations") for c in d[k] if c not in "\t\n"):
        raise ValueError("Control chars")
    if any(word in d["title"].lower() for word in ("api key","password","secret token")):
        raise ValueError("Title may contain secrets")
    return d
if __name__=="__main__":
    for arg in sys.argv[1:]:
        p=Path(arg)
        if p.suffix!=".json" or p.parent.as_posix()!="hq/deliveries" or p.stem.startswith("_"):
            raise SystemExit("Invalid delivery path")
        data=validate(json.loads(p.read_text(encoding="utf-8")))
        if data["task_id"]!=p.stem:
            raise SystemExit("ID and path mismatch")
        print("VALID_DELIVERY:"+data["task_id"])
