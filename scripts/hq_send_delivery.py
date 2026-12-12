#!/usr/bin/env python3
"""Send ONE owner-approved delivery email on a labeled, merged HQ pull request.

Run ONLY from workflow event. No external dependencies.
Requires Gmail OAuth secrets in GitHub Actions; never prints access tokens.
"""
import base64
import json
import os
import re
import sys
import urllib.parse
import urllib.request
from email.message import EmailMessage
from email.utils import formataddr
from urllib.parse import urlparse

OWNER = "edwardlim1004"
LABEL = "hq-deliver"
DRIVE_RE = re.compile(r"(?mi)^Delivery-Drive-URL:\s*(https://(?:drive\.google\.com|docs\.google\.com)/[^\s<>]+)\s*$")
TASK_RE = re.compile(r"(?mi)^Delivery-Task-ID:\s*([A-Za-z0-9_-]{3,64})\s*$")

def api_request(url, data=None, bearer=None, method=None):
    headers = {"Accept": "application/json"}
    if bearer:
        headers["Authorization"] = "Bearer " + bearer
    if data is not None:
        headers["Content-Type"] = "application/x-www-form-urlencoded" if isinstance(data, str) else "application/json"
        data = data.encode() if isinstance(data, str) else json.dumps(data).encode()
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.load(resp)

def is_allowed_drive_link(link):
    u = urlparse(link)
    return u.scheme == "https" and u.netloc in ("drive.google.com", "docs.google.com") and not u.username and not u.password and not u.query and not u.fragment

def extract_delivery(payload):
    if payload.get("action") != "closed": raise ValueError("Only closed PR events")
    pr = payload.get("pull_request") or {}
    sender = (payload.get("sender") or {}).get("login")
    if sender != OWNER or pr.get("merged") is not True:
        raise ValueError("Not merged by authorized owner")
    labels = {x.get("name") for x in pr.get("labels", [])}
    if LABEL not in labels: raise ValueError("Missing delivery label")
    body = pr.get("body") or ""
    drive = DRIVE_RE.search(body)
    task = TASK_RE.search(body)
    if not drive or not task or not is_allowed_drive_link(drive.group(1)):
        raise ValueError("Missing valid approved Task ID and Drive result link")
    number = pr.get("number")
    sha = (pr.get("merge_commit_sha") or "")
    if not isinstance(number, int) or not re.fullmatch(r"[0-9a-f]{40}", sha):
        raise ValueError("Missing immutable merge evidence")
    pr_url = pr.get("html_url") or ""
    if not re.fullmatch(r"https://github\.com/edwardlim1004/AI-project-center-interface-main/pull/[0-9]+", pr_url):
        raise ValueError("Invalid PR URL")
    return {"task": task.group(1), "drive":drive.group(1),"pr":pr_url,
            "sha":sha,"number":number}

def main():
    payload = json.loads(open(os.environ["GITHUB_EVENT_PATH"],encoding="utf8").read())
    try: item = extract_delivery(payload)
    except ValueError as e:
        print("SKIPPED: "+str(e))
        return 0
    required = ("HQ_NOTIFICATION_EMAIL","GOOGLE_OAUTH_CLIENT_ID",
                "GOOGLE_OAUTH_CLIENT_SECRET","GOOGLE_OAUTH_REFRESH_TOKEN")
    if any(not os.getenv(k) for k in required):
        print("BLOCKED: Gmail configuration missing; email not sent",file=sys.stderr)
        return 2
    recipient = os.environ["HQ_NOTIFICATION_EMAIL"]
    if not re.fullmatch(r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",recipient):
        raise ValueError("Invalid recipient")
    token = api_request("https://oauth2.googleapis.com/token",urllib.parse.urlencode({
        "client_id":os.environ["GOOGLE_OAUTH_CLIENT_ID"],
        "client_secret":os.environ["GOOGLE_OAUTH_CLIENT_SECRET"],
        "refresh_token":os.environ["GOOGLE_OAUTH_REFRESH_TOKEN"],
        "grant_type":"refresh_token"}))["access_token"]
    msgid = "edward-hq-"+str(item["number"])+"-"+item["sha"][:16]+"@edward-ai-hq.example"
    # Deduplicate via already-SENT RFC822 Message-ID; no local memory needed.
    q = urllib.parse.quote("in:sent rfc822msgid:"+msgid,safe="")
    previous = api_request("https://gmail.googleapis.com/gmail/v1/users/me/messages?q="+q,bearer=token)
    if previous.get("messages"):
        print("SKIPPED: already sent for immutable merge")
        return 0
    msg = EmailMessage()
    msg["To"] = recipient
    msg["Subject"] = "[Edward AI HQ][완료결과] "+item["task"]
    msg["Message-ID"] = "<"+msgid+">"
    msg.set_content(
        "Edward AI HQ 최종 결과물이 승인된 GitHub 병합으로 접수되었습니다.\n\n"
        "TASK-ID: "+item["task"]+"\n"
        "Drive 결과물: "+item["drive"]+"\n"
        "GitHub 검토 및 병합 증거: "+item["pr"]+"\n"
        "Merge SHA: "+item["sha"]+"\n\n"
        "이 메일은 결과물 안내입니다. 결제·송금·입찰 승인이 아닙니다.\n"
        "공유 범위 및 결과물 접근권한은 Drive에서 별도로 확인하십시오.\n")
    raw=base64.urlsafe_b64encode(msg.as_bytes()).decode().rstrip("=")
    result=api_request("https://gmail.googleapis.com/gmail/v1/users/me/messages/send",
                       {"raw":raw},bearer=token)
    if not result.get("id"): raise RuntimeError("Gmail did not confirm send")
    print("SENT: delivery notification accepted by Gmail; task="+item["task"])
    return 0
if __name__ == "__main__":
    try: sys.exit(main())
    except Exception as e:
        # Prevent printing full OAuth request URL, tokens or message body.
        print("ERROR: delivery failed safely; class="+type(e).__name__,file=sys.stderr)
        sys.exit(1)
