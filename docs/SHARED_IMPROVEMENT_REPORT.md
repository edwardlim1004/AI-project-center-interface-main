# Shared improvement report contract

Status: proposal; not deployed or integration-tested.

Both interfaces should resolve the same report ID through an authenticated private service. Public static pages must contain no private report data, credentials, or private report URLs. Never treat hiding a UI element as authorization.

## Report schema
- report_id, revision, created_at, updated_at, owner_role
- change_summary, implementation_status (proposed/implemented/verified/blocked)
- evidence_refs (access-controlled), test_results, blockers, next_action
- metrics: cache_hits, cache_misses, measured_tokens, completed_artifacts, verified_revenue, verified_cost; unknown values are null

## Feedback lifecycle
Feedback has feedback_id, report_id, base_revision, authenticated_actor, timestamp, action, comment and status. Both interfaces read the same canonical record. Writes require server-side authorization, idempotency keys and revision checks; stale writes return conflict. Approval is separate from publication. Append audit events; never overwrite history. No automatic spend or deployment.

## Improvement workstreams
1. Cache versioned, validated outputs by content hash, source revision, language and model configuration. Invalidate stale sources; isolate private data.
2. Use task-specific deadlines, heartbeat, bounded retries, cooldown and capability-aware fallback. Use atomic leases and fencing tokens for handoff; do not assume consumer subscriptions expose APIs.
3. Reuse verified content for platform-specific drafts; preserve sources and licensing; no automatic public posting.
4. Add independent modules and regression tests; verify mobile layouts and restore procedures.

## Acceptance gates (all pending)
- Both authenticated interfaces resolve the same report ID and revision.
- Feedback written in either interface appears in the other; duplicate and stale writes are rejected.
- Unauthorized access and public artifact leakage are blocked.
- Simulated worker failure transfers ownership once; stale worker cannot write.
- Cache reuse and token metrics are measured; unknowns remain null.
- Existing UI and workflows pass regression checks.

This document is a public-safe interface contract only. Private reports and actual operational metrics must remain in an authorized private store. No production change is implied.
