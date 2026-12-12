"""Send user-only approval request through Gmail API. Environment secrets are never printed."""
import base64
import json
import os
import sys
import urllib.parse
import urllib.request
from email.message import EmailMessage
from html import escape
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
        "결재 링크: "+item["approval_url"],
        "결재 명령: /hq approve "+item["task_id"]+" "+item["commit_sha"],
        "수정 요청 명령: /hq revise "+item["task_id"]+" "+item["commit_sha"],
        "반려 명령: /hq reject "+item["task_id"]+" "+item["commit_sha"],
        "결과 고정 SHA: "+item["commit_sha"],
        "",
        "이 메일은 결재 요청입니다. 링크 클릭이나 메일 수신만으로 승인·결제되지 않습니다.",
        "금전 지급, 자동 입찰, 운영 배포는 사용자 별도 명시 승인 필요."
    ]))
    # HTML buttons are navigation only; actual approval requires authenticated GitHub review.
    title=escape(item["title"])
    task=escape(item["task_id"])
    summary=escape(item["summary"])
    limits=escape(item["limitations"])
    result=escape(item["result_url"],quote=True)
    ci=escape(item["ci_url"],quote=True)
    approval=escape(item["approval_url"],quote=True)
    sha=escape(item["commit_sha"])
    html=f"""<html><body style="font-family:Arial,sans-serif;color:#18293e;background:#f3f6fb;padding:22px">
      <div style="max-width:630px;margin:auto;background:#fff;border:1px solid #dce4ed;border-radius:12px;padding:25px">
        <div style="font-size:12px;font-weight:bold;color:#147b76">EDWARD AI HQ · PROJECT REVIEW</div>
        <h2 style="margin:14px 0">{task} — {title}</h2>
        <p><strong>독립 검토:</strong> {escape(item["author_ai"])} → {escape(item["reviewer_ai"])}</p>
        <p><strong>결과 요약:</strong> {summary}</p>
        <p><strong>미확인·주의:</strong> {limits}</p>
        <p><a href="{result}">📄 Drive 최종 결과물 확인</a> &nbsp; <a href="{ci}">✅ 검증 결과 보기</a></p>
        <p style="font-size:12px;color:#59677c">고정 결과 SHA: {sha}</p>
        <div style="background:#f2f6ff;padding:14px;border-radius:8px">
           <p style="margin-top:0"><strong>승인 · 수정 요청 · 반려</strong></p>
           <p style="font-size:13px">아래 버튼을 눌러 로그인된 GitHub PR의 댓글란에서 아래 명령 중 하나를 입력하고 제출하세요. 프로젝트 작성자 본인도 댓글로 결재할 수 있으며, 계정·Task ID·고정 SHA 검증 후 기록됩니다.</p>
           <a href="{approval}" style="display:inline-block;padding:11px 17px;border-radius:7px;color:#fff;background:#1555a0;text-decoration:none;font-weight:bold">프로젝트 결재 화면 열기</a>
        </div>
        <p style="font:12px monospace;background:#f7f8fb;padding:9px;overflow-wrap:anywhere">/hq approve {task} {sha}<br>/hq revise {task} {sha}<br>/hq reject {task} {sha}</p>
        <p style="font-size:12px;color:#8a3e1a">버튼 클릭만으로 승인되지 않습니다. 업무 결재와 금전 결제는 별개이며, 입찰·송금·배포는 자동 실행되지 않습니다.</p>
      </div></body></html>"""
    msg.add_alternative(html,subtype="html")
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
