# Starting a project with Codexicon

Codexicon begins deliberately unconfigured. Define the project contract before selecting a stack, then let Build create, consume, and verify local tasks without intermediate sign-offs.

For a visual overview of the lifecycle, workflow routing, token model, and safety boundaries, open [the live interactive template playbook](https://bnet47.github.io/codexicon/repo-template-playbook.html). The same guide is available locally at `docs/repo-template-playbook.html`.

## What you need

- Codex opened at the repository root.
- Python 3.10 or newer for the template validation and hooks.
- Git when you want branches, worktrees, commits, CI, or pull requests.
- A short description of the problem, intended user, outcome, and real constraints.

Do not add provider accounts, API keys, databases, or deployment services before the project actually needs them.

## 1. Create a clean project copy

From a reviewed Codexicon source checkout, generate a clean starter.
If you used GitHub's template button, treat that copy as the source for this
command. GitHub copies the source's development records along with the harness.

```bash
python scripts/codexicon.py scaffold /path/to/new-project
python scripts/codexicon.py doctor --root /path/to/new-project
```

The scaffold uses an explicit safe allowlist, omits the source `SPEC.md`,
`TASKS.md`, internal briefs/plans/checkpoints/receipts/evaluation records, and
refuses protected paths or an existing target. Read [clean Codexicon starters](docs/scaffolding.md)
for the complete interface and smoke-test contract. The new project begins
with `$discover`.

For an established repository, do not copy the template over it. From a separate trusted Codexicon source, invoke `$adopt-codexicon` or run `python scripts/codexicon.py inspect TARGET`. Review the read-only inventory, especially existing guidance, hooks, canonical scripts, CI, and project facts. Run `adopt TARGET --apply` only after authorizing those repository writes; conflicts remain untouched for deliberate integration.

Open the resulting directory in Codex from its root. Review and trust `.codex/config.toml` and `.codex/hooks.json`; project configuration and hooks do not run until the project is trusted.

Before changing the template, confirm its baseline:

```bash
./scripts/lint.sh
./scripts/test.sh
./scripts/security.sh
```

On native Windows:

```powershell
./scripts/lint.ps1
./scripts/test.ps1
./scripts/security.ps1
```

The commands check the pre-init harness, including a disposable task selection.
After initialization, these entry points run the application's checks.

`python scripts/codexicon.py doctor` diagnoses harness structure without assuming the project is still an unconfigured template. `python scripts/codexicon.py verify` runs the platform-native lint, test, and security scripts in canonical order.

## 2. Define the project before the technology

Invoke:

```text
$discover
```

Codex will clarify only consequential unknowns and create or amend the active contract in root `SPEC.md`. Be ready to describe:

- the problem or cost today;
- the specific person or role affected;
- the observable outcome the project should create;
- constraints such as platform, deadline, existing systems, compliance, or budget;
- explicit non-goals;
- evidence that would show the project is useful.

A strong starting prompt is:

```text
$discover

We need to solve [problem] for [user]. Success means [observable outcome].
Known constraints: [constraints]. Out of scope: [non-goals].
```

Avoid choosing a framework or database in this step unless an existing organizational constraint has already chosen it.

## 3. Configure the real development environment

After `SPEC.md` passes `spec-check`, invoke:

```text
$init
```

Initialization should:

1. select the smallest suitable stack;
2. fill the project identity in `AGENTS.md`, `README.md`, and `agent_docs/`;
3. create the real source and test structure;
4. replace the template command stubs with working setup, development, lint, and test commands;
5. configure stack-specific CI that runs the canonical checks;
6. create `.env.example` only if real environment variables are required, using names and non-secret examples only;
7. update `.gitignore` for actual generated output;
8. complete the applicable security and operations baseline in `agent_docs/`;
9. preserve the credential scan while adding stack-specific dependency or image audits;
10. record a stack-appropriate SAST decision, using repository-level CodeQL default setup when eligible or documenting the selected alternative or reason it is not applicable;
11. decide whether external context is needed and leave MCP absent or disabled until its server and tools are reviewed;
12. verify setup on the supported developer platforms.

When Git is enabled, inspect any existing hooks path before asking Codex to run `scripts/install-git-hooks.sh` (or `.ps1`). The tracked hooks scan before commit and run full lint, tests, and security before push.

Tell Codex about fixed technology, hosting, runtime, or compatibility constraints before `$init`. If you have no stack preference, let it recommend the smallest reversible option. Use `$architecture-review` before accepting a database, framework, ownership boundary, or deployment choice that would be expensive to reverse.

Initialization does not authorize a commit, remote, push, or deployment. State those requests explicitly if wanted.

## 4. Build the first useful slice

Try a small CLI example in a disposable starter or adopted project. From the
maintainer checkout, copy `tests/fixtures/first_change_cli.py` to `report.py`
in that project. Remove the `if values else None` guard to reproduce the
defect. Ask Codex to return count zero and a null mean on empty input while
preserving the existing result for numeric input.

Run `python report.py` before and after the change. After the repair, it should
exit zero and emit `{"count": 0, "mean": null}`. Run `python report.py 2 4`
and check count 2 and mean 3. Use `$discover` to record the CLI's behavior
if the project needs its first contract. Use `$quick` for a known repair
covered by that contract. For a
multi-step change, capture observable checks in SPEC and track them in TASKS.
At handoff, include the changed path and both command results. Open a fresh
Codex session, read the handoff, and rerun the checks. Record the entry point,
inputs and expected output in `agent_docs/operations.md`.

Start with the smallest complete behavior that proves value. Describe the outcome and done conditions rather than prescribing every edit.

Choose only the workflow the change needs:

| Situation | Workflow |
|---|---|
| Clear change affecting a few files | `$quick` with an existing trace or minimal authorized `SPEC.md` amendment |
| Feature behavior or approach is genuinely uncertain | `$brainstorm` |
| Precise requirement needs a durable contract | `$spec` |
| Approved multi-step spec needs task decomposition | `$write-plan` creates/validates root `TASKS.md` |
| Multi-task implementation from `TASKS.md` | `$autonomous-build` |
| Existing durable plan needs execution | `$execute-plan` adapts into `$autonomous-build` |
| Medium/high-complexity work with independent lanes | `$engineering-loop` |
| Explicit search for an external agent skill | `$find-skills` |
| Existing repository needs Codexicon inspection, adoption, or update | `$adopt-codexicon` |
| Upstream GitHub or skill-source research | `github-researcher` |
| Reproducible failure has an unknown cause | `$investigate` |
| Expensive-to-reverse technical choice | `$architecture-review` |
| App or website experience needs intentional visual execution | `$design-experience` |
| Positioning, messaging, campaign, or launch work | `$create-marketing` |
| Customer-facing work needs an anti-slop quality gate | `$review-creative` |
| Current changes need an independent check | `$review` |
| First launch or material production change needs an evidence gate | `$production-readiness` |
| Direction is drifting or repeatedly blocked | `$retro` |

Example:

```text
$quick Add the first health endpoint.

Done when it returns the documented response, has a focused test, and the
repository lint and test commands pass. Do not add deployment yet.
```

Codex can select these workflows automatically. Name a skill when you want to force that exact workflow.

All implementation routes use the same root `SPEC.md` → `TASKS.md` contract. The
persisted task states are `TODO`, `ACTIVE`, `BLOCKED`, and `DONE`; queue outcomes are
`READY`, `RESUME_ACTIVE`, `BLOCKED`, `COMPLETE`, and `INVALID`. When an authorized
Build has no register, it creates the smallest traced `TASKS.md` without another
approval turn. `$quick` does not invent task IDs when no register is needed. Pure
explanations and read-only reviews do not create or amend either artifact.

The primary agent is the default sole writer in the shared checkout. An explicitly
chosen `implementer` may write one bounded task sequentially; the primary agent
re-reads the changed paths and owns integration and final verification. Runnable
work continues without a suggested-next-prompt stop.

### Optional sustained execution

If the current client offers native Goal mode, it may be used optionally when
you explicitly request sustained work toward a defined outcome. Availability is
client-dependent and unmeasured here unless a client smoke test says otherwise;
Goal mode is not required for this template and does not replace the portable
`SPEC.md` → `TASKS.md` contract.

Continuation has distinct cases: active-turn chaining is only work performed
while the current turn is alive; compaction recovery rereads the authoritative
contract and register; restart after termination begins a fresh session from
those files; and cancellation or a stop request is respected without an
automatic relaunch. In a plain-session resume, run `tasks-next --json` and use
`resume` when relevant to select the `ACTIVE` or next runnable task.

Neither Goal mode nor persistence grants Git, deployment, publication, or
external-write authority. Build remains local and Git-free; those actions stay
with an explicitly authorized `$ship` workflow. No daemon, scheduler, or
third-party memory service is part of the default template.

### Capability policy and evidence

Read the validated project-local policy at `.codex/capabilities.toml` with
`python scripts/codexicon.py capabilities --json`. It reports the selected
profile (`strict`, `balanced`, or `autonomous`), its bounded budgets, review
thresholds, and focused/Build/Ship verification tiers. The policy is guidance
for the existing loop, not a daemon, scheduler, second task engine, or source
of Git, deployment, credentials, external-write, or publication authority.

Build work starts with a task-specific acceptance rubric. Run a focused check,
critique the weakest important aspect, and refine only meaningful, reversible,
directly related work inside the declared scope. Stop at acceptance with fresh
evidence, plateau, repeated failure, budget exhaustion, or a human boundary.
The configured review route is selective: risk, changed-file threshold, and
enabled public-API, security, architecture, or test-complexity signals can
require a read-only reviewer. Record a stable finding ID and exactly one
`accepted`, `fixed`, `rejected`, or `not_applicable` disposition per finding.

Focused checks belong to the current writer; Build completion belongs to the
primary writer and needs fresh task-relevant evidence. Ship is human-owned:
commit-only Ship requires full lint, test, filesystem-security, and
tracked/history checks without release or publication evidence, while
publish/merge/deploy requires that exact explicit authority plus release and
publication checks. Use the append-only `agent_docs/decisions/` journal for
consequential assumptions; related scope must be small, reversible, directly
related, and within the declared system boundary, with authority, product,
schema/data, security, destructive, credential, production, migration, legal,
external-write, publication, or deployment changes escalated explicitly.

Use the [maintainer capability matrix](https://github.com/bnet47/codexicon/blob/main/docs/evals/capability-matrix.md) for evidence claims. It distinguishes
deterministic fixtures from live-client behavior with versions/dates,
denominators, expected/observed outcomes, and explicit unmeasured fields; raw
tool names are not compatibility evidence.

Adaptive routing is optional and disabled by default. Delegate only eligible
non-trivial work with the complete task envelope, `max_depth = 1`, and
primary-owned review/integration. Keep ineligible work on the primary path and
label routing as configured-but-unverified or unavailable when the client does
not expose reliable effective values. Do not pin a model/provider identity or
change defaults without paired direct-versus-routed evidence.

### Customer-facing execution

For an app or website, establish real users, tasks, content, brand constraints, and success evidence before asking for visual polish. Use:

```text
$design-experience Build the agreed customer flow. Inspect the existing product,
shape the information and states before styling, then verify rendered mobile and
desktop output. Use real evidence and do not invent customer proof.
```

For positioning, copy, a launch, or a campaign, provide the audience, offer, objective, approved proof, channel, action, and measurement constraints. Use:

```text
$create-marketing Create the agreed assets. Separate sourced facts, assumptions,
and unknowns; adapt the central argument to each channel; do not publish or send.
```

Before release, run `$review-creative` independently. It checks rendered behavior and accessibility, claim integrity, brand and channel fit, and generic generated patterns. It reports findings but does not edit, publish, send, activate spend, or replace the engineering-focused `$review`.

## 5. Give Codex efficient task prompts

For most development work, a useful prompt contains four things:

```text
Outcome: [observable result]
Done when: [acceptance evidence]
Constraints: [compatibility, security, scope, or platform limits]
Authority: [whether Git, deployment, or external writes are allowed]
```

You normally do not need to paste repository files or repeat the rules in `AGENTS.md`. Codex should inspect only the relevant paths and follow the existing context map.

When correcting work, provide the failing behavior, exact error, or changed requirement. Avoid pasting entire logs when the decisive excerpt is enough.

## 6. Keep token use low without weakening development

- Invoke `$concise` when you want shorter progress updates and final responses.
- Keep technical reasoning, code, commands, errors, tests, security evidence, and review findings exact.
- Ask for targeted inspection instead of repository-wide summaries.
- Do not require a spec, plan, ADR, checkpoint, or subagent for a small clear change.
- Use subagents only for concrete independent work where parallelism or context isolation offsets their extra tokens.
- Keep durable repository rules in `AGENTS.md`; put details in skills or `agent_docs/` so they load only when relevant.
- Do not lower reasoning effort, verification depth, tool-output limits, or compaction thresholds merely to reduce tokens.

## 7. Work with project documentation

Use each location for one kind of truth:

| Information | Location |
|---|---|
| Durable commands, boundaries, and workflow routing | `AGENTS.md` |
| Current system shape and integrations | `agent_docs/architecture.md` |
| Entities, ownership, and persistence | `agent_docs/data-model.md` |
| Project-specific conventions | `agent_docs/conventions.md` |
| Security boundaries, threats, privacy, and assurance | `agent_docs/security.md` |
| Operations, recovery, observability, and release safety | `agent_docs/operations.md` |
| Accepted technical decisions | `agent_docs/decisions/` |
| Active contract | `SPEC.md` |
| Active task register | `TASKS.md` |
| Historical briefs and plans | `agent_docs/briefs/`, `agent_docs/plans/` |
| Implementation plans | `agent_docs/plans/` |
| Requested handoff checkpoints and retrospectives | `agent_docs/sessions/` |
| Codex configuration and extension details | `docs/codex.md` |

Do not put temporary task state or long explanations in `AGENTS.md`; it is loaded into every task. Use root `SPEC.md` for the active contract and `TASKS.md` for a multi-task queue. `.codex-state/` is local verification state, not project memory.

## 8. Verify and ship deliberately

During Build, run the narrowest focused check after each task. When the queue is complete, run the canonical full checks:

```bash
./scripts/lint.sh
./scripts/test.sh
./scripts/security.sh
```

Then use `$review` for an acceptance-focused review when risk warrants it.

Before a first production launch or a material production change, invoke:

```text
$production-readiness
```

It returns READY, READY WITH ACCEPTED RISK, or NOT READY from current evidence. Unknown recovery, authorization, rollback, or ownership is a gap; only the accountable human can accept a named residual risk.

Git is deferred until `$ship`. During Build, do not create branches or worktrees, stage files, commit, or push. Git authority is intentionally granular during Ship:

- “commit” authorizes a local commit only;
- “push” authorizes a commit when needed and a push from a non-protected branch;
- “open a PR” or “ship” authorizes verification, commit, push, and a draft pull request;
- none of these authorizes deployment.

Use `$ship` only after stating the action you want. Production deployment and writes to external systems always require separate explicit authorization.

## Project-start checklist

- [ ] Repository opened at its root in Codex.
- [ ] Project configuration and hooks reviewed and trusted.
- [ ] Template lint and tests pass.
- [ ] Fresh Git repository or intended existing repository confirmed.
- [ ] `$discover` charter approved.
- [ ] `$init` replaced all template command stubs.
- [ ] Project identity and ownership placeholders removed.
- [ ] Real CI runs the same lint and test contract as local development.
- [ ] Canonical security scan passes locally and in CI.
- [ ] Static analysis is enabled for the actual stack, or its alternative or non-applicability is documented with an alert owner.
- [ ] Repository Git hooks are installed or an existing equivalent is documented.
- [ ] Environment variables documented only when required; no credentials tracked.
- [ ] External integrations are absent or reviewed, least-privilege, and explicitly enabled.
- [ ] Security and operations owners/boundaries are documented for the actual project.
- [ ] First slice has observable acceptance criteria.
- [ ] Git, external-write, and deployment authority stated explicitly.
- [ ] `$production-readiness` passes before launch.

After this checklist, use ordinary outcome-based prompts and let the repository route Codex to the smallest workflow that fits the work.
