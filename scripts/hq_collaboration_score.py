"""Evidence gate for AI-to-AI helper bonus. Offline, no API calls."""
from urllib.parse import urlparse

FIELDS = {"task_id","author_ai","helper_ai","reviewer_ai","benchmark_products",
"help_request","help_artifact_url","baseline","after","quality_gate","independent_review",
"regressions","critical_security_issues","core_objective_improved"}
AGENTS={"ChatGPT","Claude","Gemini"}
def valid_https(url):
    try:
        u=urlparse(url)
        return u.scheme=="https" and bool(u.hostname) and not u.username and not u.password
    except (ValueError,TypeError):
        return False
def evaluate(report):
    """Return separate, capped helper reward; never certify completion."""
    missing=FIELDS-set(report)
    if missing: return {"bonus":0,"eligible":False,"reason":"MISSING_FIELDS","missing":sorted(missing)}
    names=[report["author_ai"],report["helper_ai"],report["reviewer_ai"]]
    if any(a not in AGENTS for a in names) or len(set(names))!=3:
        return {"bonus":0,"eligible":False,"reason":"NOT_THREE_INDEPENDENT_AGENTS"}
    products=report["benchmark_products"]
    if not isinstance(products,list) or len(products)<2 or any(
        not isinstance(p,dict) or not all(isinstance(p.get(k),str) and p[k].strip() for k in ("name","url","checked_at","scenario"))
        or not valid_https(p["url"]) for p in products
    ):return {"bonus":0,"eligible":False,"reason":"BENCHMARK_UNVERIFIED"}
    if not isinstance(report["help_request"],str) or not report["help_request"].strip() or not valid_https(report["help_artifact_url"]):
        return {"bonus":0,"eligible":False,"reason":"HELP_EVIDENCE_MISSING"}
    if report["quality_gate"]!="PASS" or report["independent_review"]!="PASS" or report["regressions"] or report["critical_security_issues"]:
        return {"bonus":0,"eligible":False,"reason":"QUALITY_GATE_BLOCKED"}
    before,after=report["baseline"],report["after"]
    if not isinstance(before,dict) or not isinstance(after,dict):
        return {"bonus":0,"eligible":False,"reason":"COMPARABLE_METRICS_MISSING"}
    if (not isinstance(before.get("test_passed"),int) or isinstance(before["test_passed"],bool) or
        not isinstance(after.get("test_passed"),int) or isinstance(after["test_passed"],bool) or
        before["test_passed"]<0 or after["test_passed"]<=before["test_passed"]):
        return {"bonus":0,"eligible":False,"reason":"NO_MEASURED_IMPROVEMENT"}
    if not isinstance(report["core_objective_improved"],bool):
        return {"bonus":0,"eligible":False,"reason":"OBJECTIVE_STATUS_UNVERIFIED"}
    return {"bonus":5 if report["core_objective_improved"] else 2,
            "eligible":True,"reason":"MEASURABLE_HELPER_CONTRIBUTION",
            "note":"For Edward audit; NOT quality score, approval or model ranking."}
