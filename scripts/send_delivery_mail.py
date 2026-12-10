"""Send user-only approval request through Gmail API. Environment secrets are never printed."""
import base64
import json
import os
import sys
import urllib.parse
import urllib.request
from email.message import EmailMessage
from pathlib import Path
try:
    from scripts.validate_delivery import validate
except ModuleNotFoundError:
    from validate_delivery import validate

def post(url,data,bearer=None):
    b=json.dumps(data).encode() if bearer else urllib.parse.urlencode(data).encode()
    headers={"Content-Type":"application/json" if bearer else "application/x-www-form-urlencoded"}
    if bearer: headers["Authorization"]="Bearer "+bearer
    req=urllib.request.Request(url,data=b,headers=headers,method="POST")
    with urllib.request.urlopen(req, timeout=20) as r:
        if r.status!=200: raise RuntimeError("Unexpected API status")
        return json.loads(r.read(100000))

def make_message(item, sender, recipient):
    msg=EmailMessage()
    msg["From"]=sender
    msg["To"]=recipient
    msg["Subject"]="[Edward AI HQ][결재요청]["+item["task_id"]+"] "+item["title"]
    msg.set_content("\n".join([
        "AI 작업의 검토가 완료되어 결재를 요청합니다.",
        "작업: "+item["task_id"]+" — "+item["title"],
        "작성 AI: "+item["author_ai"]+" / 독립 검토: "+item["reviewer_ai"],
        "요약: "+item["summary"],
        "미확인: "+item["limitations"],
        "산출물: "+item["result_url"],
        "PR: "+item["pull_request_url"],
        "CI: "+item["ci_url"],
        "검토 링크: "+item["approval_url"],
        "결과 고정 SHA: "+item["commit_sha"],
        "",
        "이 메일은 결재 요청입니다. 링크 클릭이나 메일 수신만으로 승인·결제되지 않습니다.",
        "금전 지급, 자동 입찰, 운영 배포는 사용자 별도 명시 승인 필요."
    ]))
    return msg

def main(paths):
    env=["HQ_NOTIFY_TO","GMAIL_SENDER","GMAIL_CLIENT_ID","GMAIL_CLIENT_SECRET","GMAIL_REFRESH_TOKEN"]
    if any(not os.environ.get(x) for x in env):
        raise RuntimeError("CONFIG_INCOMPLETE: required Gmail OAuth or recipient settings missing")
    recipient=os.environ["HQ_NOTIFY_TO"]
    sender=os.environ["GMAIL_SENDER"]
    # Restricted to one intended personal inbox for the first rollout.
    if recipient.lower()!="edwardlim1004@gmail.com" or sender.lower()!="edwardlim1004@gmail.com":
        raise RuntimeError("MAILBOX_NOT_ALLOWLISTED")
    token=post("https://oauth2.googleapis.com/token",{
        "client_id":os.environ["GMAIL_CLIENT_ID"],
        "client_secret":os.environ["GMAIL_CLIENT_SECRET"],
        "refresh_token":os.environ["GMAIL_REFRESH_TOKEN"],
        "grant_type":"refresh_token"
    }).get("access_token")
    if not token: raise RuntimeError("TOKEN_REFRESH_FAILED")
    for p in paths:
        item=validate(json.loads(Path(p).read_text(encoding="utf-8")))
        if Path(p).stem!=item["task_id"]: raise ValueError("Path identity mismatch")
        msg=make_message(item,sender,recipient)
        raw=base64.urlsafe_b64encode(msg.as_bytes()).decode("ascii")
        post("https://gmail.googleapis.com/gmail/v1/users/me/messages/send",{"raw":raw},bearer=token)
        print("DELIVERY_EMAIL_SENT task="+item["task_id"])

if __name__=="__main__":
    try:
        main(sys.argv[1:])
    except Exception as e:
        # Never echo URL-bearing exceptions, which may include credential data.
        print("DELIVERY_EMAIL_FAILED "+type(e).__name__,file=sys.stderr)
        raise SystemExit(1)
