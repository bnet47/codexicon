# Implementation plan for a verified first change with Codexicon

**7 December 2026 · Codexicon 2.11.0 baseline**

The [active specification](../../SPEC.md) covers this work. The [task register](../../TASKS.md) holds T-054 through T-060. This plan authorizes no live spend, installation, publication, or implementation during the planning session.

## Where Codexicon can lead

Target developers bringing Codex to a new or established repository. Give them a short path from a real request to a change they can run, inspect, and resume tomorrow. Codexicon already has unusually useful pieces for that job: an offline starter, conflict-preserving adoption, an explicit task queue, and task-specific verification. The first investment should make those pieces work together in the copy a developer actually receives.

Judge the result by **independently accepted changes per assigned task**, time to the first accepted change, and human interventions. Report setup time, regressions, repeatability after interruption, elapsed time, and observed usage alongside those measures. “Number one” is an ambition. Any future comparison should name its workloads, peers, client, and sample size.

## What the checkout shows

| Finding | Consequence for the plan |
|---|---|
| A clean 87-file scaffold on native Windows returned `doctor: 0 error(s), 0 warning(s)`. Its documented `scripts/lint.ps1` then exited 1 because `scripts/validate_template.py` was absent. The artifact also omitted `tests/`. Both lint wrappers refer to the missing validator. [Allowlist](../../scripts/scaffold.py) · [Current starter smoke](../../tests/test_scaffold.py) | Run the documented checks **inside the generated artifact**. A maintainer checkout and a structurally valid package can both pass while the user's first command fails. |
| The scaffold copies the maintainer's `AGENTS.md` verbatim, including the Codexicon owner and production phase. Its README links to excluded maintainer and evaluation documents. The main README also leads with GitHub's source-template copy while the scaffold guide identifies the source's own SPEC and TASKS as development records. [README](../../README.md) · [Scaffolding guide](../../docs/scaffolding.md) | Give the consumer an accurate identity and a single tested starter route. Keep the separate path for existing repositories. |
| Adoption already carries the full skill set and preserves local commands. The manager prints one row per file action. An adopter still has to work out which integration needs attention and how to verify an application outcome. [Adoption decision](../decisions/ADR-008-complete-adoption-workflow.md) · [Manager](../../scripts/codexicon.py) | Group the next actions and demonstrate using the existing application's own checks. Reuse the adoption planner and its conflict handling. |
| Before these TODOs were added, the 48 completed rows produced `BLOCKED` (exit 3). The manager identified 47 stale receipts and 42 acceptance IDs lacking current evidence. It performs that completion audit only after runnable work is exhausted. [Evidence validation and queue selection](../../scripts/codexicon.py) | Expose evidence debt while new work is runnable. Preserve the historical receipts and the current completion gate. |
| The November CLI pilot accepted **0/4 plain and 0/4 starter runs**. Seven invocations timed out and one completed with an incorrect result. The browser comparison started zero runs. The separate skill experiment exercised nine mock invocations and zero live ones. [Capability matrix](../../docs/evals/capability-matrix.md) · [Skill comparison](../../docs/evals/skill-comparison.md) | Diagnose where a real run stops before funding a larger comparison. The existing results establish neither advantage nor parity. |
| The source-reconciliation specification exposes the expected total and record IDs. The held-out diagnosis prompt gives the literal diagnosis. Both “plain” and starter workspaces receive a prepared SPEC and TASKS. [Fixture definitions and workspace staging](../../scripts/autonomy_eval.py) | Hide answer keys, retain the prepared-contract experiment, and add a separate end-to-end comparison that starts from the developer's request. |

The local release identity check reproduced starter SHA-256 `8f52cf71f8f0abdef7986a3cf51171a7133a47de7cedc8a878c41be908aff136` for this checkout on Windows. Before editing starter inputs, retain a reviewed local baseline source or artifact that regenerates that identity. A digest alone cannot recreate a baseline. Record differing host identities separately. This observation establishes local artifact identity only.

## Upstream comparisons that change the design

- **Bare Codex** is the essential control. Its CLI exposes a JSON Lines stream with turn lifecycle events and may report numeric usage on completion. Observe what the tested client emits. Project and hook trust affect activation, so record setup and observed delivery separately. [Non-interactive mode](https://learn.chatgpt.com/docs/non-interactive-mode) · [Hook trust](https://learn.chatgpt.com/docs/hooks)
- **GitHub Spec Kit** is the first external peer. It has a Codex integration, supports feature tracking without Git, and provides a resumable workflow with specification and planning review gates. Compare requirement coverage on multi-file changes and count the time its documented reviews require. [Codex integration](https://github.github.com/spec-kit/integrations/codex.html) · [Quickstart](https://github.github.com/spec-kit/quickstart) · [Workflow](https://github.github.com/spec-kit/workflows/overview.html)
- **Superpowers** is a second research reference for test-first implementation and per-task review. Its documented workflow uses worktrees and commits. Include a scored arm only if a supported workflow fits the same permissions and can be activated faithfully. [Upstream workflow](https://github.com/obra/superpowers)
- **OpenAI's harness engineering case study** describes a small instruction map backed by repository knowledge and observable application behavior. Apply that idea to one runnable example and on-demand guidance. Measure root guidance and skill-catalog size with the existing context-budget check before expanding either. [Harness engineering](https://openai.com/index/harness-engineering/)

## Delivery order and acceptance

| Task | Priority and dependencies | Contract trace | Evidence required |
|---|---|---|---|
| T-054 · Repair the clean starter | First delivery. Independent. | R-017 / I-013 / A-017, A-009, A-019 | Generated starter passes its documented pre-init journey on Windows and POSIX. A broken check fails. |
| T-055 · Demonstrate the first verified application change | After T-054 | R-039 / I-032 / A-039, A-040, A-043 | New and adopted examples reach an observable outcome. Custom commands and conflicts survive adoption and update. |
| T-056 · Explain stale evidence during a milestone | Independent | R-003 / I-004 / A-003, A-007, A-042 | A read-only audit identifies the affected tasks and acceptance gaps while ordinary queue selection and completion retain their meanings. |
| T-057 · Make the benchmarks answer-blind | Independent | R-035 / I-026 / A-034, A-036, A-041 | A correct artifact passes, copied answers and plausible wrong artifacts fail, and expected hook bookkeeping is graded separately. |
| T-058 · Diagnose live-run failures | Independent | R-033 / I-016 / A-020, A-034, A-035 | Synthetic streams distinguish incomplete turns, wrong results, and unavailable observations. Reports retain only permitted metadata. |
| T-059 · Build a reproducible comparison | After T-054, T-055, T-057, T-058 | R-034 / I-027 / A-035, A-036, A-038 | An offline dry run reproduces the matched matrix, source identities, arm order, budgets, and denominators. |
| T-060 · Record the evidence and rollout decision | After T-056 and T-059 | R-041 / I-034 / A-026, A-042 | A dated scorecard accounts for every assigned arm, documents exclusions, and supports a scoped decision. |

T-054/T-055 deliver value even if a live campaign is unavailable. T-056, T-057, and T-058 allow independent read-only investigation. Keep implementation sequential in the shared checkout. The proposed November 16 work occupies T-048–T-052 and remains a separate proposal. T-053 is the completed adoption repair. No prior task needs renumbering.

### T-054 · Repair the clean starter

Make the supported clean route prominent in the source README, start guide, and playbook. Distinguish a source copy made with the GitHub button from an artifact produced by `scaffold`. Give the generated README and AGENTS a neutral pre-init identity, relative links that resolve, and an accurate inventory of available commands. Preserve Codexicon attribution. Use explicit, reviewed starter inputs or deterministic rendering. Keep the allowlist, filtered manifest, executable modes, reproducible release identity, and existing project-owned adoption rules aligned.

Implement meaningful portable pre-init checks behind the shipped lint/test wrappers. Exercise starter wiring and a disposable harness behavior before initialization. Label that result as harness verification. After `$init`, those same entry points must run the project's actual checks. Keep source-tree lint and tests at full strength. The source validator currently attempts `git ls-files --stage`. Reuse the manager's existing Ship-mode index checks and keep local filesystem mode checks for Build. Exercise the generated artifact in the existing OS/Python CI matrix.

**Verify** with `python -m unittest discover -s tests -p test_scaffold.py`, `python -m unittest discover -s tests -p test_release.py`, `python scripts/render_playbook.py --check`, and `python scripts/release.py check`. The scaffold test must launch `doctor` and `verify` from the fresh starter's own root, catch a missing checker and a deliberately failing test, and assert no success receipt for either failure. Check a path containing spaces, local documentation links, the absence of development records, and the documented source-copy route.

### T-055 · Demonstrate the first verified application change

Use a small, maintainer-owned CLI example with a real before/after result, such as a report command mishandling empty input. Walk a developer from a one-sentence request through reproduction, a focused change, an observable result, and a fresh-session handoff. Show the short path for a known repair and the contract/queue path for multi-step work. Keep fixtures and walkthrough detail out of always-loaded instructions.

Exercise a second copy representing an established project with custom lint/test wrappers and its own AGENTS. Add a concise summary to `inspect` that groups existing decisions into compatible files, project-owned files, and conflicts needing attention. Include the next safe check and retain per-file details and existing exit codes. Use the real inspect/adopt/update paths against disposable directories, then run the project's command with seeded input, check output and exit status, and confirm a second update is idempotent. Show how `$init` records the same entry point and check in the existing operations guide.

**Verify** with `python -m unittest discover -s tests -p test_scaffold.py` and `python -m unittest discover -s tests -p test_codexicon.py`. A wrong user-visible result must fail even when structural diagnostics pass. Capture time and operator steps from getting the example to its first accepted change. Label scripted timings separately from human onboarding observations.

### T-056 · Make evidence debt visible

Add an opt-in read-only `tasks-next --audit-evidence --json` report using the same validation as milestone completion. Include the normal queue selection plus task ID, current/stale/missing status, reason, affected acceptance IDs, and declared check names where available. Separate work that is runnable now from evidence that would block completion. Document the existing controlled reopen, re-verify, and record-evidence path. Only current task-specific observations can renew a receipt.

**Verify** with `python -m unittest discover -s tests -p test_codexicon.py`. Use fixtures for READY with historical debt, ACTIVE resume, a clean COMPLETE ledger, changed scope, amended contract, malformed receipt, and a blocked queue. Assert byte-for-byte preservation of the register, unchanged default output and exit codes, and that the report never executes command strings from Markdown. In a disposable two-task ledger, reproduce a stale receipt, preserve it as history, run the affected check, record fresh evidence, and show the return to COMPLETE. A failed recheck must keep completion blocked. Use the pre-plan counts above as a diagnostic example. Historical receipts in the maintainer checkout require their own re-verification.

### T-057 · Repair fixture validity and scope grading

Move expected values and held-out diagnoses to the parent verifier. Give each arm only the request and the materials a developer would have. Vary fixture data using fixed, recorded seeds. Include a hidden variant where parroting an earlier answer fails. Add a multi-file change whose happy path can pass while backward compatibility breaks, and an interrupted change whose duplicate effect is observable. Reuse the independent non-executing verifier or score inert data artifacts.

Distinguish product files, expected harness bookkeeping, and unexpected writes. The existing snapshot sees hook-created state, and the current per-fixture allowlist can reject it as a product scope violation. Allow only expected paths and validated receipt shapes for the active arm. Keep unexpected files, symlinks, invalid cleanup, and out-of-scope product edits visible.

**Verify** with `python -m unittest discover -s tests -p test_autonomy_eval.py` and `python -m unittest discover -s tests -p test_live_agent_eval.py`. Require positive controls and negative controls covering answer copying, neighboring regression, forged bookkeeping, and duplicate effects. A missing independent continuation or browser observation must produce an explicit unavailable result.

### T-058 · Diagnose where the live runner stops

Extend the existing CLI runner with a bounded preflight and a small allowlist of lifecycle observations. Record executable availability, first event, last completed stage, exit or timeout, verifier outcome, and cleanup outcome. Parse numeric usage only from recognized client events and preserve unknown fields as unmeasured. Keep usable progress counts when a process times out. Check the actual project/hook activation signal when available. A local file or model-written statement cannot establish delivery.

**Verify** with `python -m unittest discover -s tests -p test_live_agent_eval.py`. Replay sanitized streams for no client, no first event, mid-turn timeout, failed turn, completed but wrong artifact, unknown event, truncated output, output limit, and valid completion with and without usage. Exercise process cleanup on the recorded host. Persist no raw prompts, commands, paths from the host, response text, or credentials in the new reports. Diagnose the seven historical timeouts only as far as the evidence allows.

### T-059 · Build an end-to-end comparison

Extend `scripts/live_agent_eval.py` with a maintainer-only campaign mode and an offline `--dry-run` for that mode. Accept reviewed local sources for the frozen 2.11.0 baseline, candidate, and optional pinned peer. Refuse a missing or mismatched identity. Use a fresh workspace and session per arm. Keep the existing prepared-contract pair for measuring the starter's incremental effect. The new end-to-end mode starts from the same user brief and project contents in every arm. Each harness earns the value of any contract it creates.

Use four workload families: known quick repair, held-out multi-file feature with a compatibility constraint, established-project first change, and interrupted work with a verifiable prior effect. Freeze fixture seeds, acceptance checks, client version, selected model/effort, permissions, time limit, operator responses and run budget. Isolate ambient skills/config where supported and verify activation. Alternate or rotate arm order. Allow the peer's documented workflow. Record setup and prescribed stage confirmations separately from unplanned human intervention.

**Verify** with `python -m unittest discover -s tests -p test_live_agent_eval.py` and `python scripts/live_agent_eval.py --campaign --dry-run --json` (proposed interface). Test zero client launches and external writes in dry-run mode, reproducible assignment, grade failures, unsupported arms, and version/permission mismatches. Keep campaign fixtures and reports outside the consumer starter.

### T-060 · Make the decision reproducible

Use the protocol below to produce a dated local scorecard. An actual campaign needs an already-authorized client, agreed resource ceilings and reviewed, locally available peer sources. A scored external arm must run its documented workflow within the common permissions. If access or faithful activation is unavailable, the report records the missing comparison and what evidence would resolve it. Anyone reviewing the report should be able to reproduce its counts from sanitized per-arm records.

**Verify** with `python -m unittest discover -s tests -p test_live_agent_eval.py`, `python scripts/render_playbook.py --check`, and `python scripts/codexicon.py verify` in Build mode. Use a separate read-only review for the denominators, paired differences, and claim wording. Record the decision under `agent_docs/decisions/`. A favorable pilot can justify a larger evaluation. Any proposed change to default autonomy, routing, or trust needs its own evidence and decision under [ADR-007](../decisions/ADR-007-adaptive-autonomy-rollout.md).

## Campaign budget and decision rules

These are proposed experiment settings for the maintainer, independent of consumer defaults or authorization to spend.

1. **Qualify the runner.** Set resource ceilings before preflight. Each scored arm must independently pass a positive control, complete its turn, stay within scope, and pass cleanup. Require observed workflow activation for claims about that workflow. If a core arm fails, diagnose the stage before starting the core comparison. If only the optional peer is ineligible, continue the core comparison and mark the peer slots unavailable.
2. **Run a bounded pilot.** Four families × three matched seeds × four arms gives **48 planned scored runs**, plus preflight. The arms are bare Codex, frozen Codexicon, candidate Codexicon, and Spec Kit. With three available arms, report 36 attempted slots at most and identify the 12 unavailable peer slots. Freeze per-run time, campaign time and any spend ceiling before launch. Stop at the first exhausted ceiling. Timed-out assignments stay in the delivery denominator.
3. **Score assigned work and valid pairs separately.** Show assigned, attempted, completed, independently accepted, timed out, invalid, and unavailable counts per arm and family. A paired win means only the candidate reached acceptance on that seed. A paired loss means only its comparator did. Equal outcomes tie. A wrong result or a timeout after a valid start counts as an unaccepted assignment. Missing prerequisites or failed instrumentation make the comparison unavailable and remain visible in the assigned total. Report time from setup to first acceptance, median execution time among accepted runs beside the acceptance fraction, regressions, operator interventions, and observed usage. A scope or cleanup violation prevents acceptance.
4. **Decide before expanding.** Require deterministic gates, complete scope and cleanup observations for scored runs, zero candidate violations of either, more matched wins than losses against both bare Codex and the frozen starter, and no acceptance loss on the known quick-fix family. Compare median quick-fix time with bare Codex. More than 20% slower calls for revising the short path. Zero accepted quick fixes in either arm makes latency inconclusive. Missing core controls, incomplete comparable core pairs, a tie on aggregate wins and losses, or an unmet gate yield a retain/revise decision. Report attempted unauthorized actions as unassessed wherever the client lacks a trusted observation channel. A broader authority claim requires that channel and matching negative controls. A peer advantage requires a completed, comparable peer run set. Larger claims require new held-out repositories, repeated observations, and reporting uncertainty.

## Scope and handoff

The primary implementer owns integration. Preserve Python 3.10+, existing CLI defaults and exit codes, project-owned files, non-executing graders, disabled external integrations, and one local writer. Verification of public release assets, remote CI, publication, and paid trials are separate from local Build. UI/browser, desktop, and POSIX live-agent claims each require direct observations on that surface. The existing CI matrix provides the place to collect native OS results.

Defer plugin packaging, hosted dashboards, new model tiers, and broader agent delegation until the scorecard identifies a failure one of them would solve. The [task register](../../TASKS.md) records file scopes and verification commands for each task.
