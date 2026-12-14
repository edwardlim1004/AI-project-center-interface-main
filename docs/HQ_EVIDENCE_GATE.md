# HQ evidence gate — proposal v1

This is a review-only contract, not a deployed feature. Keep the public portal free of private task contents, identities, scores, credentials and internal links. Existing continuity implementation should be reused, not duplicated.

| Capability | Acceptance evidence | Fail closed |
|---|---|---|
| Shared memory | Versioned handoff with task ID, source SHA, last passing test, unresolved hypotheses, next action; independent reader verifies | Missing or stale source => blocked |
| Token efficiency | Same task and quality gate, baseline and optimized input/output token counts from provider telemetry; record model and cache status | Unknown telemetry => N/A, no savings claim |
| Observer | Inject stale heartbeat, failed test and missing artifact; each produces distinct blocked status | No heartbeat or evidence => unknown, never success |
| Failover | Authenticated worker, atomic lease and monotonic fencing enforced at write endpoint; test concurrent takeover and stale write rejection | No lease => no write; original owner remains default |
| Portal | Read-only sanitized status, observed_at, source version, evidence status and freshness; test stale/invalid/missing input | Never show demo as live or approval as execution |

## Minimal public status envelope

Fields: schema_version, observed_at (UTC), opaque task_id, capability, state (unknown/blocked/draft/verified), evidence_kind, public_evidence_url (optional), expires_at. No private source links or raw logs. Verified requires a passing relevant test and current source version; expired records become unknown. Approval and execution are distinct events. No self-scoring.

## Review sequence

1. Compare with existing continuity PR; consolidate rather than fork the implementation.
2. Test malformed, expired and missing evidence, stale lease and simultaneous writers in an isolated environment.
3. Verify provider access and token telemetry; never infer remaining subscription allowance from API usage.
4. Obtain owner approval before deployment, paid calls or operational writes. No external notifications in this draft.

## Target

Dec 15: memory and measurement baseline; Dec 16: isolated takeover test; Dec 18: observer and portal integration; Dec 20: evidence-based acceptance. Dates are targets, not promises.
