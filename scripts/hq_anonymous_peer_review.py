"""Owner-private versus team-anonymous cross-AI review reports.

Input must come from a *private trusted adapter* where authenticated_reviewer
is supplied from verified provider identity, never from author-controlled form fields.
This script does NOT implement authentication, storage, mail or scheduled delivery.
"""
import argparse
import json
import os
from collections import defaultdict
from pathlib import Path

WEIGHTS={"goal":25,"correctness":25,"ux":20,"security":15,"efficiency":15}
MIN_REVIEWS=4
MIN_DISTINCT_REVIEWERS=2
AGENTS={"ChatGPT","Claude","Gemini"}

def validate(event):
    author=event["author"]
    reviewer=event["authenticated_reviewer"]
    if author not in AGENTS or reviewer not in AGENTS or author==reviewer:
        raise ValueError("self-review or unknown AI")
    # Scoring independence applies to the *artifact under evaluation*, not
    # the whole project. Generic comments/QA do not automatically disqualify.
    # For an artifact-specific assessment, the trusted adapter must supply its
    # complete contributor list from verified versioned provenance.
    contributors=event.get("artifact_contributors")
    if contributors is not None:
        if (not isinstance(contributors,list) or not contributors
                or any(a not in AGENTS for a in contributors)
                or author not in contributors):
            raise ValueError("invalid artifact contributor provenance")
        if event.get("contributor_provenance_verified") is not True:
            raise ValueError("artifact contributor provenance unverified")
        if reviewer in contributors:
            raise ValueError("reviewer contributed to scored artifact")
    else:
        # Legacy data without artifact-level provenance is conservatively
        # restricted: a task-wide helper cannot score the same outcome.
        helpers=event.get("helpers",[])
        if not isinstance(helpers,list) or any(h not in AGENTS for h in helpers):
            raise ValueError("invalid helper list")
        if reviewer in helpers:
            raise ValueError("helper cannot score their contributed deliverable")
    if event.get("identity_verified") is not True:
        raise ValueError("reviewer identity not verified by trusted submitter")
    scores=event["scores"]
    if set(scores)!=set(WEIGHTS) or any(
        type(scores[k]) not in (int,float) or not (0<=scores[k]<=limit)
        for k,limit in WEIGHTS.items()
    ):
        raise ValueError("invalid weighted score breakdown")
    evidence=event.get("evidence")
    if not isinstance(evidence,str) or not evidence.startswith("https://") or not evidence.strip():
        raise ValueError("grounded evidence URL is required")
    if not isinstance(event.get("reason"),str) or len(event["reason"].strip())<15:
        raise ValueError("substantiated rationale required")
    if not isinstance(event.get("task_id"),str) or not event["task_id"].strip():
        raise ValueError("task id required")
    return sum(scores.values())

def compile_reports(events):
    """Return (owner-only full report, privacy-thresholded anonymized summary)."""
    verified=[]
    rejected=[]
    for i,event in enumerate(events):
        try:
            score=validate(event)
            # Keep full record only in owner view, but no network or storage.
            verified.append({"task_id":event["task_id"],"author":event["author"],
                "reviewer":event["authenticated_reviewer"],"score":score,
                "scores":event["scores"],"evidence":event["evidence"],
                "reason":event["reason"],"reviewed_at":event.get("reviewed_at"),
                "helper_ai":event.get("helper_ai"),"help_impact":event.get("help_impact")})
        except (ValueError,KeyError,TypeError) as exc:
            rejected.append({"record_number":i+1,"error":type(exc).__name__})
    private={"classification":"OWNER_ONLY","owner":"edwardlim1004@gmail.com",
        "verified_reviews":verified,"invalid_submissions":rejected,
        "note":"Do not copy this into shared Drive or public GitHub."}
    grouped=defaultdict(list)
    for v in verified: grouped[v["author"]].append(v)
    public={"classification":"TEAM_ANONYMOUS_AGGREGATE",
        "identity_disclosure":"NONE","results":{},
        "warning":"With just 3 AIs, non-attribution is not absolute. Publish only after independent access/privacy checks."}
    for name in sorted(AGENTS):
        rows=grouped[name]
        unique={r["reviewer"] for r in rows}
        if len(rows)>=MIN_REVIEWS and len(unique)>=MIN_DISTINCT_REVIEWERS:
            public["results"][name]={
                "status":"AGGREGATED",
                "mean_score":round(sum(r["score"] for r in rows)/len(rows),1),
                "review_count_band":"4+"}
        else:
            public["results"][name]={"status":"INSUFFICIENT_PRIVATE_REVIEWS","mean_score":None}
    return private,public

def write_private_file(path, payload):
    p=Path(path)
    # refuse publishing raw identities into a repository-controlled tree
    resolved=p.resolve()
    if any((root / ".git").exists() for root in [resolved.parent,*resolved.parents]):
        raise ValueError("owner-only report path cannot be inside a Git repository")
    p.parent.mkdir(parents=True, exist_ok=True)
    flags=os.O_WRONLY|os.O_CREAT|os.O_EXCL
    fd=os.open(str(p),flags,0o600)
    with os.fdopen(fd,"w",encoding="utf-8") as stream:
        json.dump(payload,stream,ensure_ascii=False,indent=2)

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--input",required=True,help="private JSON list from trusted authenticated provider")
    ap.add_argument("--owner-out",required=True,help="owner-only report outside repository")
    ap.add_argument("--team-out",required=True,help="identity-redacted aggregate JSON")
    args=ap.parse_args()
    inp=Path(args.input).resolve()
    if any((root/".git").exists() for root in [inp.parent,*inp.parents]):
        raise ValueError("private input must not be stored in a Git repository")
    owner,team=compile_reports(json.loads(inp.read_text(encoding="utf-8")))
    write_private_file(args.owner_out,owner)
    Path(args.team_out).write_text(json.dumps(team,ensure_ascii=False,indent=2),encoding="utf-8")
    print("Compiled; owner-only source remains outside shared repository; no email sent.")

if __name__=="__main__":
    main()
