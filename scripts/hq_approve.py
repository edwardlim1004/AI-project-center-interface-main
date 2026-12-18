"""Owner-only authenticated HQ decision; no merge/deployment/payment."""
import json, os, re, sys, urllib.request
PATTERN=re.compile(r"^/hq (approve|revise|reject) ([A-Z][A-Z0-9_-]{2,50}) ([0-9a-f]{40})$")
OWNER="edwardlim1004"
def parse(event, pr):
    if (event.get("action")!="created" or
        (event.get("comment") or {}).get("user",{}).get("login")!=OWNER or
        (event.get("issue") or {}).get("pull_request") is None):
        return None
    match=PATTERN.fullmatch((event["comment"].get("body") or "").strip())
    if not match:return None
    decision,task,sha=match.groups()
    if pr.get("head",{}).get("sha")!=sha:
        raise ValueError("HEAD_SHA_CHANGED")
    body=pr.get("body") or ""
    if not re.search(r"(?m)^Delivery-Task-ID:\s*"+re.escape(task)+r"\s*$",body):
        raise ValueError("TASK_ID_MISMATCH")
    if pr.get("state")!="open":
        raise ValueError("PR_NOT_OPEN")
    return decision,task,sha

def request(method, path, payload=None):
    token=os.environ["GITHUB_TOKEN"]
    repo=os.environ["GITHUB_REPOSITORY"]
    url="https://api.github.com/repos/"+repo+path
    headers={"Authorization":"Bearer "+token,"Accept":"application/vnd.github+json",
             "X-GitHub-Api-Version":"2022-11-28"}
    data=json.dumps(payload).encode() if payload is not None else None
    if data:headers["Content-Type"]="application/json"
    req=urllib.request.Request(url,headers=headers,data=data,method=method)
    with urllib.request.urlopen(req,timeout=15) as resp:
        return json.load(resp)

def main():
    event=json.load(open(os.environ["GITHUB_EVENT_PATH"],encoding="utf-8"))
    if os.environ.get("GITHUB_REPOSITORY")!="edwardlim1004/AI-project-center-interface-main":
        raise ValueError("WRONG_REPO")
    issue=(event.get("issue") or {}).get("number")
    if not isinstance(issue,int) or not (event.get("comment") or {}).get("body","").startswith("/hq "):
        return
    if (event.get("comment") or {}).get("user",{}).get("login")!=OWNER:return
    pr=request("GET","/pulls/"+str(issue))
    checked=parse(event,pr)
    if not checked:return
    decision,task,sha=checked
    status={"approve":"HQ_APPROVED_NEXT_STEP","revise":"HQ_REVISION_REQUIRED","reject":"HQ_REJECTED"}[decision]
    # This is an audit comment only; the next AI must check the current commit SHA.
    message=("[HQ decision verified] "+status+"\n"
             +"TASK-ID: "+task+"\nCommit SHA: "+sha+"\n"
             +"Actor: "+OWNER+"\n"
             +"This does not merge code, change production, pay, or bid. "
             +"The next work stage must validate this unchanged SHA and policy gate.")
    request("POST","/issues/"+str(issue)+"/comments",{"body":message})
    print("RECORDED "+status+" task="+task)

if __name__=="__main__":
    try:main()
    except (ValueError,KeyError) as exc:
        print("BLOCKED "+str(exc),file=sys.stderr);sys.exit(1)
    except Exception as exc:
        print("BLOCKED "+type(exc).__name__,file=sys.stderr);sys.exit(1)
