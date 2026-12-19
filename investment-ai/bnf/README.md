# INV-BNF-001 — BNF Quant Lab
Research only; thresholds are hypotheses, not authenticated BNF rules. No trade execution or private data on this public repository.
## V1
CSV date,open,close (single symbol; adjusted consistently). Signal at close, fill at following open; exit based on close return or time then next open. Cost is percent of entry notional, no leverage, one position. Final open position is marked to close; not a completed trade. No intraday fills, actual volume/limit/halts, portfolio or benchmark simulation. User data is local only.
## Planned V2/V3
Market regime, sector, liquidity, empirical percentile; then calibrated prediction with separate time splits. Data provider and coverage not yet verified.
## Validation gates
Point-in-time membership including delisted securities, corporate actions, no future information, transaction costs, walk-forward, crisis-excluded robustness, benchmark comparison, portfolio drawdown and risk, 3AI independent reviews with identical hashed evidence under docs/AI_REVIEW_GOVERNANCE.md. No self-rating; unresolved critical findings block promotion. Deployment and actual trading are not authorized by this PR.
## Proposed review roles
Implementation and reproducibility; independent statistical challenge; independent data/source and UI challenge. Assignment and execution are not yet verified.
## Source limitations
Original shared blog was unavailable; strategy inspired by general mean-reversion concepts. No historical performance claim in this module.
