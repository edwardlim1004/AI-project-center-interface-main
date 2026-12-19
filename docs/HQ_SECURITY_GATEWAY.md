# HQ security gateway (reference implementation)

Not deployed. Run `python -m unittest discover -s tests -p test_hq_gate.py` from repository root. No credentials are committed. Use unique randomly generated server-side credentials; test fixtures are not production credentials.

The gate authenticates distinct AI identities, restricts the observer, denies unknown actions, binds single-use owner approvals to actor and exact request digest, expires approvals and records successful authorizations atomically in SQLite. Authorization is not execution. No provider adapter exists yet.

Before production: authenticated owner UI (MFA), separate AI credentials and rotation/revocation, provider resource allowlists and exact payload hash verification, enforce create-only writes and comment ownership, authenticated private report service, durable audit including denials and outcomes, execution reconciliation and idempotency at provider, concurrency and failure tests, rate limits, secure transport. Never put credentials or SQLite state in GitHub Pages. Disable direct privileged provider access for AI workers; shared owner account bypasses this gate otherwise. Restrict public deployment to static safe assets. No real delete, deployment, payment or permission change is authorized by this PR.
