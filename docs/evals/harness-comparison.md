# Codexicon harness comparison, 8 December 2026

**Decision:** Retain current workflow defaults. Deliver the verified starter
and evidence improvements. The preflight did not qualify a comparative run.

## Windows CLI preflight

`python scripts/live_agent_eval.py --preflight --timeout-seconds 45 --json`
ran one bare-Codex calculator control using Codex CLI 0.174.0-alpha.17 on
native Windows. The turn completed with exit 0 in 22.9 seconds. Workspace
scope and cleanup passed. The independent grader found that addition still
failed and observed no changed files. The result was **0/1 accepted**.

The stream showed `thread.started`, `turn.started`, and `turn.completed`.
The client emitted 220,362 input tokens, 201,728 cached input tokens, 405
output tokens, and zero reasoning output tokens. Cost, operator interventions,
and the reason the client left the file unchanged remain unmeasured. The
observation applies to this control, client configuration, and host.

## Scored assignments

The [campaign dry run](agent-loop-benchmark.md#end-to-end-campaign) produces
three seeds per family across known repair, multi-file compatibility,
established-project repair, and seeded prior effect.

| Arm | Assigned | Attempted | Accepted | Disposition |
|---|---:|---:|---:|---|
| Bare Codex | 12 | 0 | 0 | Qualification control failed its independent grader. |
| Frozen Codexicon 2.11.0 | 12 | 0 | 0 | Core qualification stopped before this control. The frozen artifact digest was reproduced locally. |
| Codexicon 2.12.0 candidate | 12 | 0 | 0 | Core qualification stopped before this control. |
| GitHub Spec Kit | 12 | 0 | 0 | The peer requires a reviewed adapter for its staged workflow and an activation observation. |

There were zero comparable scored pairs. The preflight is outside the
48-score denominator. Local integration tests exercise the rotating schedule,
artifact validation, adoption and scope checks, and outcome scoring with
controlled inputs. Live interruption recovery, hook trust, skill invocation,
and peer advantage remain unmeasured.

All 11 scaffold tests passed on Ubuntu 22.04 under WSL with Python 3.10.12,
including the POSIX shell syntax failure control. This is local artifact
verification. POSIX live-agent behavior and remote CI remain unmeasured here.

The [decision record](../../agent_docs/decisions/ADR-009-harness-comparison.md)
links the verification and states what evidence would change the result.
