# Edward AI HQ Continuity v0.4 · Cross-Review Learning Loop

Standalone HTML screen: `index.html`. The dashboard fetches only **public GitHub PR states**, and labels API failure as unknown. It does not infer actual AI token usage, throughput, quality or uptime.

## Features delivered
- Responsive command center for ChatGPT, Claude, Gemini.
- Actual public status for PR #51/#52/#53 of the real-estate project, and HQ PR #5.
- Temporary handoff planning for quota/server/delay/competency scenarios; separate permanent role approval by Edward.
- No model is automatically paused, invoked, or re-assigned. A simulation record cannot authorize production changes.
- Task-specific independent review evidence form and improvement feedback loop.
- Disallows self-review; requires owner-scoped GitHub URL and reviewer note; timestamps each manual demo event.
- Review acceptance only displayed for `>=5` task reviews per author; denominators count both pass and revision/rejection, but no production scores are claimed.
- Captures task difficulty and optional time; comparisons need matching task types/difficulty/adequate evidence.
- Exports handoff and cross-review records to JSON; users must explicitly submit them to approved shared Drive/GitHub logs. No silent synchronization.

## Honest limitations
- Real cross-AI performance logs do not yet exist in the connected central repository. N/A is displayed, not invented performance percentages.
- No cross-provider OAuth, API budget/usage collection, heartbeat, lease/lock, idempotent reassignment, Gmail production delivery, or credentialed GitHub approval implementation.
- Only Edward can approve a permanent assignment or risky code/data/financial action.
- 'Self-improvement' means versioned prompts/checklists/workflow allocation derived from feedback, **not** live model-weight fine-tuning.
- This is a draft, not yet deployed to public GitHub Pages.

## Connection priorities
1. Central immutable cross-review event schema and GitHub Issue/PR provenance.
2. Drive read access per AI plus isolated write zones; independent reviews.
3. Observable heartbeat and usage/budget signals from model-runner API.
4. Safe failover with lease, execution lock, and a recovery proof.
5. Real scorecards by task class, difficulty, revision, time, evidence quality, cost.
6. Authorized notifications and Edward approval gate.
