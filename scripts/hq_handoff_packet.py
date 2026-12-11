"""Offline handoff packet checks; never grants a lease or invokes an AI."""
import re
from urllib.parse import urlparse
REQUIRED={"task_id","artifact_id","task_goal","input_sources","last_verified_sha","last_successful_ci_url","tests_passed","verified_facts","hypotheses_to_revalidate","known_failures","unattempted","owner_before","backup","handoff_reason","event_id","lease_epoch","status"}
AI={"ChatGPT","Claude","Gemini"}
URL_RE=re.compile(r"^https://github\.com/edwardlim1004/[A-Za-z0-9_.-]+/actions/runs/[0-9]+$")
SHA_RE=re.compile(r"^[a-fA-F0-9]{40}$")
def validate_packet(packet):
    if not isinstance(packet,dict): raise ValueError("packet must be an object")
    if REQUIRED-set(packet): raise ValueError("required handoff fields missing")
    if packet["owner_before"] not in AI or packet["backup"] not in AI or packet["owner_before"]==packet["backup"]:raise ValueError("invalid backup")
    if packet["handoff_reason"] not in {"QUOTA","OUTAGE","TIMEOUT"}:raise ValueError("invalid reason")
    if packet["status"]!="HANDOFF_REQUESTED":raise ValueError("handoff cannot self-authorize")
    if not isinstance(packet["lease_epoch"],int) or isinstance(packet["lease_epoch"],bool) or packet["lease_epoch"]<1:raise ValueError("invalid epoch")
    if not SHA_RE.fullmatch(str(packet["last_verified_sha"])):raise ValueError("invalid SHA")
    if not URL_RE.fullmatch(str(packet["last_successful_ci_url"])):raise ValueError("invalid CI provenance")
    for key in ("task_id","artifact_id","task_goal","event_id"):
        if not isinstance(packet[key],str) or not packet[key].strip():raise ValueError("empty field")
    for key in ("input_sources","tests_passed","verified_facts","hypotheses_to_revalidate","known_failures","unattempted"):
        if not isinstance(packet[key],list) or any(not isinstance(v,str) for v in packet[key]):raise ValueError("invalid list")
    for link in packet["input_sources"]:
        v=urlparse(link)
        if v.scheme!="https" or not v.hostname or v.username or v.password:raise ValueError("invalid source URL")
    forbidden={"reviewer_identity","raw_score","access_token","secret","credential","evaluation_score"}
    if any(k in packet for k in forbidden):raise ValueError("confidential fields prohibited")
    return {"status":"VALID_PACKET_ONLY","authorized_execution":False,"note":"Runtime fencing and independent source verification remain required"}
