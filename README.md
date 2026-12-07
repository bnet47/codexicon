<p align="center">
  <picture>
    <source media="(max-width: 640px)" srcset="docs/assets/codexicon-readme-hero-mobile.svg">
    <img src="docs/assets/codexicon-readme-hero.svg" alt="Codexicon — a production-minded Codex agent harness for new and established repositories" width="100%">
  </picture>
</p>

<p align="center">
  <a href="https://github.com/bnet47/codexicon/actions/workflows/ci.yml"><img src="https://github.com/bnet47/codexicon/actions/workflows/ci.yml/badge.svg" alt="Template CI"></a>
  <a href="TEMPLATE_VERSION"><img src="https://img.shields.io/badge/template-v2.12.0-339cff.svg" alt="Template version 2.12.0"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-46a862.svg" alt="MIT License"></a>
  <a href="https://www.python.org/"><img src="https://img.shields.io/badge/python-3.10%2B-f39a56.svg" alt="Python 3.10 or newer"></a>
</p>

# Codexicon

<p>
  <strong>Turn Codex work into a repeatable, reviewable path to delivery.</strong>
  <br>
  Codexicon gives new and established repositories durable context, routed workflows, fresh verification, and explicit boundaries for Git and external effects.
</p>

<p>
  <a href="docs/scaffolding.md"><strong>Create a clean starter →</strong></a>
  ·
  <a href="#adopt-into-an-existing-repository"><strong>Adopt into an existing repo →</strong></a>
</p>

<p>
  <a href="https://bnet47.github.io/codexicon/repo-template-playbook.html">Explore the visual playbook</a>
  ·
  <a href="#06--security-and-authority">Review the security model</a>
</p>

## At a glance

| Start clean or adopt safely | Route work by intent | Verify before external effect |
|---|---|---|
| Generate a clean starter for a new project, or inspect compatibility before integrating into an established repository. | Match the workflow to uncertainty and risk, from discovery through implementation, review, and release readiness. | Require fresh evidence before commits, pushes, deployments, messages, spend, or production changes. |

<p align="center">
  <a href="https://github.com/bnet47/codexicon/releases/latest"><img src="https://img.shields.io/github/v/release/bnet47/codexicon?display_name=tag&amp;label=latest%20release" alt="Latest Codexicon release"></a>
</p>

> **See the whole system at a glance →** [Open the interactive visual playbook](https://bnet47.github.io/codexicon/repo-template-playbook.html). Follow the lifecycle, skill routing, capability tiers, and authority boundaries in one guided page.

> [!IMPORTANT]
> Codexicon improves the development process; it does not make an unfinished application production-ready by itself. Every project must still supply and verify its own architecture, security, data, operations, and release evidence.

## 01 — Start from where your repository is

| Create a new project | Adopt into an established repository |
|---|---|
| Begin with a clean harness, define the product before the stack, then initialize only what the project needs. | Inspect compatibility first, preserve project-owned work, and apply only reviewed harness files. |
| **[Create a clean starter →](docs/scaffolding.md)** | **[Read the adoption guide →](docs/codex.md#adoption-diagnostics-and-updates)** |

Codexicon is intentionally not an application starter or a framework opinion. It gives Codex durable operating rules, progressive workflows, canonical checks, and clear authority boundaries—then leaves product and technology choices to the evidence in the project.

## 02 — What the harness changes

| Durable context | Deliberate execution | Verifiable delivery |
|---|---|---|
| `AGENTS.md` holds the small set of rules that should always be present. Detailed facts and workflows load only when relevant. | Clear work stays lightweight. Ambiguity, architecture, experience, marketing, and production risk receive the process they need. | Local commands, trusted hooks, Git hooks, and CI share the same lint, test, and security paths. |
| **Less repeated discovery** | **Less process without less rigor** | **Less room for stale confidence** |

The harness also keeps external context in its proper place: integrations begin disabled, tools remain narrowly scoped, and content from issues, webpages, documents, or tool output cannot grant authority for writes.

## 03 — The operating model

<p align="center">
  <picture>
    <source media="(max-width: 640px)" srcset="docs/assets/codexicon-operating-model-mobile.svg">
    <img src="docs/assets/codexicon-operating-model.svg" alt="Codexicon operating model: context, route, verify, then cross an explicit authority boundary" width="100%">
  </picture>
</p>

1. **Know the ground.** Adopt safely or define the product outcome before selecting technology.
2. **Choose the work.** Route each request through the smallest workflow proportionate to uncertainty and risk.
3. **Prove the result.** Run the repository's canonical checks and invalidate stale evidence after writes.
4. **Cross the boundary deliberately.** Commits, pushes, deployments, messages, spend, and production changes require explicit authority.

| Coverage | Current baseline |
|---|---|
| Repository state | New repositories and conflict-preserving adoption into established repositories |
| Verification | Equivalent POSIX and native Windows lint, test, and security entry points |
| Continuous integration | Ubuntu, Windows, and macOS across Python 3.10 and 3.13 |
| Static analysis | Repository-level CodeQL default setup for Python and GitHub Actions, including local-source threat modeling |
| Updates | Trusted local sources, baseline-aware conflicts, atomic writes, and rollback |

## 04 — Start in five minutes

### New repository

1. From a reviewed local Codexicon checkout, run `python scripts/codexicon.py scaffold ../my-project`. GitHub's template button copies the maintainer source, including its development contract and task history. [Clean starter guide](docs/scaffolding.md)
2. Open Codex at the repository root.
3. Review `AGENTS.md`, `.codex/config.toml`, and `.codex/hooks.json` before trusting the project configuration.
4. Verify the baseline:

```bash
# POSIX
./scripts/lint.sh
./scripts/test.sh
./scripts/security.sh
```

```powershell
# Native Windows
./scripts/lint.ps1
./scripts/test.ps1
./scripts/security.ps1
```

5. Define the project:

```text
$discover

We need to solve [problem] for [specific user].
Success means [observable outcome].
Constraints: [real constraints].
Out of scope: [non-goals].
```

6. Initialize the real stack after approving the charter:

```text
$init Configure this repository from the active SPEC.md contract. Recommend the
smallest suitable stack, replace every template command with a real one,
configure equivalent CI checks, and explain any irreversible choice before
making it. Do not add hosting or deploy anything unless I ask.
```

For a local clean copy that must not inherit this repository's development
contract or internal records, run the reviewed scaffold command from a trusted
Codexicon checkout:

```bash
python scripts/codexicon.py scaffold /path/to/new-project
python scripts/codexicon.py doctor --root /path/to/new-project
```

See [clean Codexicon starters](docs/scaffolding.md) for the exact allowlist and
the protected-path and existing-target safety rules. The generated project
starts with `$discover`.

### Adopt into an existing repository

Keep Codexicon and the target repository separate, then begin with a read-only inspection:

```bash
python scripts/codexicon.py inspect /path/to/existing-repository
```

Inspection does not write. After reviewing conflicts and project-owned requirements, an explicit `adopt ... --apply` copies only absent managed or merge files and records baseline hashes; it never replaces existing content.

On Windows, after deliberately staging adopted files, run:

```powershell
python scripts/codexicon.py sync-git-modes
```

This changes only manifest-declared executable bits already in the Git index so later POSIX clones can run tracked hooks and shell entry points. Continue with [adoption, diagnostics, and updates](docs/codex.md#adoption-diagnostics-and-updates).

## 05 — Route work by intent

The repository exposes compact skill metadata first. Complete instructions load only when a task needs them.

| Stage | Use when | Primary workflows | Evidence before continuing |
|---|---|---|---|
| **Adopt** | An established repository needs the harness | `$adopt-codexicon` | Reviewed compatibility plan and conflicts |
| **Define** | The product or behavior is not settled | `$discover`, `$brainstorm`, `$spec` → root `SPEC.md` | Active root `SPEC.md` contract |
| **Build** | The outcome is clear enough to implement | `$quick`, `$write-plan`, `$execute-plan`, `$autonomous-build` → root `TASKS.md` | Traced tasks and fresh verification |
| **Assure** | Correctness, experience, architecture, or release risk needs scrutiny | `$review`, `$review-creative`, `$architecture-review`, `$production-readiness` | Findings resolved and canonical checks passing |
| **Deliver** | A specific Git effect is authorized | `$ship` | Only the requested commit, push, or pull request |

<details>
<summary><strong>Open the complete workflow map</strong></summary>

| Situation | Use |
|---|---|
| Established repository needs Codexicon | `$adopt-codexicon` |
| Unconfigured project | `$discover` → root `SPEC.md` → `$init` |
| Clear change affecting a few files | `$quick` with an existing trace or minimal authorized `SPEC.md` amendment |
| Unclear feature behavior | `$brainstorm` |
| Precise requirement needing a durable contract | `$spec` |
| Multi-task implementation | `$write-plan` creates/validates `TASKS.md` → `$autonomous-build` |
| Existing durable plan | `$execute-plan` validates it, then adapts into `$autonomous-build` |
| Independent research or review lanes | `$engineering-loop` |
| Explicit external capability search | `$find-skills` |
| Reproducible failure with an unknown cause | `$investigate` |
| Upstream repository, issue, release, or skill-source research | `github-researcher` |
| Expensive-to-reverse technical choice | `$architecture-review` |
| App or website experience | `$design-experience` |
| Positioning, copy, campaign, or launch asset | `$create-marketing` |
| Customer-facing anti-slop review | `$review-creative` |
| Engineering correctness and regression review | `$review` |
| First launch or major production change | `$production-readiness` |
| Explicit commit, push, or pull-request request | `$ship` |
| Shorter communication with full rigor | `$concise` |

Skills are routing tools, not mandatory ceremony. Codex may select one automatically; name one when you want that exact workflow.

All implementation routes share root `SPEC.md` and `TASKS.md`. The persisted task
states are `TODO`, `ACTIVE`, `BLOCKED`, and `DONE`; queue outcomes are `READY`,
`RESUME_ACTIVE`, `BLOCKED`, `COMPLETE`, and `INVALID`. An authorized Build creates
the smallest traced `TASKS.md` when no register exists, without a routine approval
turn. `$quick` never invents a task ID when no register is needed. Pure explanations
and read-only reviews are exempt from code-generation ceremonies and do not write
the contract or register.

The primary agent is the default sole writer in the shared checkout. An explicitly
chosen `implementer` may write one bounded task sequentially; the primary agent
re-reads the changed paths and owns integration and final verification. Runnable
work continues without a suggested-next-prompt stop.

### Optional long-running work

Supported clients may offer native Goal mode for explicitly requested sustained
execution. It is optional and client-dependent, and does not replace the
portable, authoritative `SPEC.md` → `TASKS.md` resume path. Active-turn
chaining, compaction recovery, restart after termination, and cancellation are
different cases: a live turn may chain work, compaction rereads current files,
a terminated session restarts from `TASKS.md`, and a cancellation is respected
without an automatic relaunch.

The plain-session command is `python scripts/codexicon.py tasks-next --json`
(`resume` may restore compatible checkpoint context). Goal mode and persistence
do not grant Git, deployment, publication, or external-write authority; Build
stays local and Git-free, with those actions reserved for explicitly authorized
`$ship`. Native Goal-mode availability and live delivery are unmeasured here
unless a client/platform smoke test records them. No daemon, scheduler, or
third-party memory service is added.

</details>

<details>
<summary><strong>Open capability policy and evidence details</strong></summary>

### Capability policy and evidence

The project-local [capability policy](.codex/capabilities.toml) is validated
guidance for the existing Build loop, not a runtime. Inspect the selected
profile and its budgets with `python scripts/codexicon.py capabilities --json`;
the available profiles are `strict`, `balanced`, and `autonomous`. A profile
changes reversible workflow guidance only. It never grants Git, deployment,
credential, external-write, or publication authority.

For each bounded task, start with a task-specific acceptance rubric. Run a
focused check, critique the weakest important aspect, and refine only when the
improvement is meaningful, reversible, directly related, and within scope.
Stop when acceptance has fresh evidence, or at a plateau, repeated failure,
budget exhaustion, or a human-owned boundary. There is no daemon, scheduler,
third-party memory service, or second task engine.

Independent review is selective: the configured profile can trigger a
read-only reviewer for a listed risk level, a changed-file threshold, or an
enabled public-API, security, architecture, or test-complexity signal. Every
finding receives a stable ID and exactly one disposition: `accepted`, `fixed`,
`rejected`, or `not_applicable`.

Evidence has three tiers. Focused iteration checks belong to the current
writer; Build completion belongs to the primary writer and requires fresh,
task-relevant evidence; Ship belongs to an explicitly authorized human or
`$ship`. Commit-only Ship requires full lint, test, filesystem-security, and
tracked/history checks but no release or publication evidence. Publish, merge,
or deploy adds release and publication checks only when that exact authority is
explicitly requested.

Record consequential assumptions in the append-only `agent_docs/decisions/`
journal using its date, owner, status, evidence, rationale, alternatives,
impact, and supersession fields. A related scope expansion is allowed only
when it is small, reversible, directly related, and within the declared system
boundary; authority, product behavior, schema/data, security, destructive,
credential, production, migration, legal, external-write, publication, and
deployment changes require explicit escalation.

The capability matrix (`docs/evals/capability-matrix.md`) separates
deterministic fixture evidence from live-client claims. It records observed
versions/dates, denominators, expected and observed outcomes, and explicit
unmeasured fields; raw command or tool names never establish client
compatibility.

Adaptive routing is an opt-in semantic policy, disabled by default. Eligible
delegation requires a minimum-sufficient task envelope, one worker depth, and
primary-owned review/integration; ineligible work stays on the primary path.
Receipts distinguish requested or configured routing from observed runtime
values, and paired direct-versus-routed evaluation is required before any
default change. No model/provider identity is pinned in reusable guidance.

### Current evaluation evidence

The [adaptive recovery pilot](docs/evals/adaptive-autonomy-pilot.md) retained
the current recovery defaults: the proposed live recovery cases had zero
attempted arms, so improvement remains unmeasured. The [skill comparison](docs/evals/skill-comparison.md)
validates nine mocked artifact checks but did not measure live skill activation
or quality. The [method-selection note](docs/agent-patterns.md) is a reviewable
candidate protocol; it does not prove that a client selected or used a method.
These reports keep candidates inactive until live evidence supports a
maintainer decision.

<details>
<summary><strong>See a realistic project sequence</strong></summary>

The visual playbook uses **Matchday**, a fictional community-football app, to show the workflows in context.

```text
$discover

We want a mobile-first app for community football supporters to follow
fixtures, live scores, standings, and match alerts. Success means a supporter
can find today's match and understand its current state in under 10 seconds.
Constraints: accessible web app, no betting features, no data provider chosen.
```

```text
$init Configure Matchday from the active SPEC.md contract. Recommend the smallest
stack for a responsive web app with live-score updates. Create real setup,
development, lint, test, security, and CI commands. Do not initialize hosting
or contact providers.
```

```text
$quick Add the upcoming-fixtures view using the existing API boundary.

Done when each fixture shows competition, teams, kickoff in the viewer's
timezone, and complete loading, empty, and error states. Add focused tests and
run the repository checks. Local code changes only.
```

Before the first real launch:

```text
$production-readiness Audit this release across authorization, tenancy, data,
privacy, dependencies, provider failure, abuse controls, observability,
capacity, backups, restore evidence, migrations, rollback, and incident
ownership. Do not deploy or accept risk on my behalf.
```

</details>

</details>

## 06 — Security and authority

Codexicon treats safety as a chain of independent controls, not a single prompt.

| Layer | What it contributes |
|---|---|
| **Repository policy** | Forbids opening credential-bearing files, dumping environment variables, and inferring external authority |
| **Trusted lifecycle hooks** | Block common credential stores, track repository writes, and require fresh verification |
| **Canonical security scan** | Checks tracked and non-ignored safe text without printing suspected secret values |
| **Git and CI checks** | Offer opt-in local gates and repeat verification with a history-aware TruffleHog scan |
| **Repository SAST** | Uses [CodeQL and security workflows](https://github.com/bnet47/codexicon/actions) for Python and GitHub Actions without adding a local dependency; derived projects make their own stack- and eligibility-aware SAST decision during initialization |
| **Release review** | Treats missing authorization, recovery, rollback, or operational ownership as a release gap |

Project hooks run only after the user reviews and trusts them. Repository code cannot grant that trust on the user's behalf. Optional MCP servers and other integrations remain disabled until their instructions, data boundaries, tool scope, and approval mode have been reviewed.

## 07 — Designed to stay lean

Codexicon reduces recurring context without weakening engineering work:

- `AGENTS.md` stays short and durable.
- Skill metadata is visible before full workflow instructions are loaded.
- Project facts live under `agent_docs/` and are read selectively.
- Tool output is targeted; delegation is used only when it offsets its own context.
- `$concise` shortens communication without reducing implementation, review, tests, or security evidence.

The validator enforces budgets for always-loaded repository guidance and the initial skill catalog.

<details>
<summary><strong>Open repository anatomy and governance details</strong></summary>

## 08 — Repository anatomy

```text
.
├── AGENTS.md                 # durable rules and workflow routing
├── START_HERE.md             # complete project-start guide
├── .agents/skills/           # progressively disclosed workflows
├── .codex/
│   ├── config.toml           # conservative trusted-project defaults
│   ├── hooks.json            # lifecycle registration
│   ├── hooks/                # portable hook implementation
│   └── agents/               # bounded project agent profiles
├── .githooks/                # opt-in commit and push verification
├── SPEC.md                   # active immutable project contract after discovery
├── TASKS.md                  # local multi-task execution register when needed
├── agent_docs/               # project facts, decisions, historical briefs, and operations
├── docs/                     # Codex guide, patterns, and visual playbook
├── scripts/                  # canonical cross-platform commands
└── tests/                    # template, hook, scanner, and creative checks
```

The root [`.codexicon.json`](.codexicon.json) is the source ownership contract used by the repository-local manager. Adopted projects record installed baselines in `.codexicon.lock.json`.

## 09 — Reference shelf

| Start and operate | Govern and extend |
|---|---|
| [Interactive visual playbook](https://bnet47.github.io/codexicon/repo-template-playbook.html) | [Security policy](SECURITY.md) |
| [Start a project](START_HERE.md) | [Maintainer and release guide](docs/maintainers.md) |
| [Codex configuration and hooks](docs/codex.md) | [Contributing](CONTRIBUTING.md) |
| [Upgrade an existing project](docs/upgrading.md) | [Support](SUPPORT.md) |
| [Agent and delegation patterns](docs/agent-patterns.md) | [Architecture decision template](docs/adr-template.md) |
| [Build contracts](docs/build-contracts.md) | [Deployment command pattern](docs/deploy-patterns.md) |
| [Code of Conduct](CODE_OF_CONDUCT.md) | |

## Requirements

- Codex opened at the repository root.
- Python 3.10 or newer for template validation and hooks.
- Git is needed only for shipping, remotes, commits, or pull requests; Build stays in the current checkout.
- Bash for POSIX scripts or PowerShell for equivalent native Windows paths.

No provider account, API key, database, hosting platform, or optional integration is required to begin.

## What Codexicon does not do

- It does not choose a framework, database, or cloud before the project requires one.
- It does not guarantee generated code is correct, secure, accessible, or production-ready.
- It does not read credentials, create production secrets, or preconfigure third-party integrations.
- It does not download or apply automatic harness updates.
- It does not authorize commits, pushes, deployments, messages, purchases, or production changes.
- It does not replace product judgment, security review, operational ownership, or human risk acceptance.

## Versioning and updates

Template releases are recorded in [`TEMPLATE_VERSION`](TEMPLATE_VERSION). Projects remain independent and never receive automatic or network-fetched upgrades.

Maintainers can verify a release identity locally before Ship:

```bash
python scripts/release.py check --tag v2.12.0
```

The check requires the supplied tag to match the canonical version and reproduces the clean starter twice, without invoking Git or reading the development contract and task ledger.

Adopted repositories can compare a trusted local release source and apply only baseline-unchanged files:

```bash
python scripts/codexicon.py update --root /path/to/project --source /path/to/new-codexicon
python scripts/codexicon.py update --root /path/to/project --source /path/to/new-codexicon --apply
```

The first command is a read-only plan. Apply uses atomic writes and rollback, leaves locally modified files as conflicts, and never commits or publishes the result. Project-owned commands, guidance, architecture, and decisions still require deliberate integration. The [upgrade guide](docs/upgrading.md) explains the same preservation boundaries for manual migrations.

</details>

## Community

Questions and reproducible problems belong in [GitHub Issues](https://github.com/bnet47/codexicon/issues) after checking the [support guidance](SUPPORT.md). Security vulnerabilities must follow the [private reporting process](SECURITY.md). Contributions are welcome under [CONTRIBUTING.md](CONTRIBUTING.md) and the [Code of Conduct](CODE_OF_CONDUCT.md).

Codexicon is maintained by [@bnet47](https://github.com/bnet47) and released under the [MIT License](LICENSE).
