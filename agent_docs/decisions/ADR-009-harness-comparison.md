# ADR-009 · Retain workflow defaults after the Windows CLI preflight

- **Date:** 2026-12-08
- **Owner:** bnet47
- **Status:** Accepted for the 2.12.0 release candidate
- **Decision:** Ship the starter, adoption diagnostics, evidence audit, and maintainer evaluation improvements. Retain existing autonomy, routing, and trust defaults.
- **Rationale:** The Windows CLI emitted a completed turn, but the independent calculator grader rejected the result. Zero scored pairs support a change to workflow defaults.
- **Alternatives considered:** Running all assigned trials would spend resources without passing the qualification gate. A local dry run verifies the assignments and reporting while preserving the distinction between runner tests and live outcomes.
- **Impact:** The public position is limited to exercised harness behavior. A future live comparison requires a qualifying client and verified artifacts. Scoring Spec Kit also requires an adapter that executes its documented stages under comparable permissions. The prior-effect fixture exercises seeded state, with live interruption limited to clients that expose a continuation signal.
- **Evidence:** [Comparison scorecard](../../docs/evals/harness-comparison.md), [benchmark protocol](../../docs/evals/agent-loop-benchmark.md), and [implementation plan](../plans/2026-12-07-codex-harness-plan.md).
