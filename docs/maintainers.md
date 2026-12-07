# Maintaining Codexicon

This guide covers the public template itself, not projects created from it.

## Release principles

- Keep the default branch usable as a fresh template at every release.
- Preserve Python 3.10 compatibility until the documented minimum changes in a reviewed release.
- Test native Windows and POSIX paths.
- Keep action revisions immutable and review upstream release notes before updating them.
- Treat skill metadata and `AGENTS.md` as recurring context with explicit budgets.
- Never publish task-local specs, machine paths, credentials, local state, or generated debris.

## Release checklist

1. Choose one canonical semantic version, update the dated notes in `TEMPLATE_VERSION`, and update `.codexicon.json` and the public README badge together.
2. Run `python scripts/release.py check --tag vX.Y.Z`; require the exact tag, public references, manifest, and reproducible clean starter identity to pass. The check is Git-free and does not inspect internal development records.
3. Confirm `README.md`, `START_HERE.md`, the visual playbook, skill catalog, root `SPEC.md`/`TASKS.md` guidance, and writer policy describe the same lifecycle.
4. Run `python scripts/codexicon.py doctor --root .` and require zero errors and warnings.
5. Run Windows and POSIX lint, tests, and security checks.
6. Run `python scripts/validate_template.py --release` only against the prepared publication source after internal development records have been excluded from that source.
7. Run the production-readiness skill validator and creative scanner when those surfaces changed.
8. Run `python scripts/skill_provenance.py verify --root .` and review any external-skill lock changes.
9. Confirm the playbook source and standalone output match.
10. Search for machine-specific paths, credentials, obsolete harness files, placeholders outside intentional project templates, and internal task records.
11. Confirm repository Actions settings require full commit SHA pins and `main` protection requires the complete Ubuntu, macOS, Windows, security, and CodeQL check set.
12. Confirm repository-level CodeQL default setup still analyzes Python and GitHub Actions with the `default` query suite and local-source threat modeling; triage open alerts explicitly and keep provider-specific SAST workflows out of the reusable template.
13. Open a pull request and require CI before merging.
14. Tag the exact merge commit as `vX.Y.Z` and publish release notes from `TEMPLATE_VERSION`.
15. Confirm the repository remains public, marked as a template, and private vulnerability reporting is enabled.

## Updating the playbook

Edit `docs/repo-template-playbook.source.html`, then run:

```bash
python scripts/render_playbook.py
python scripts/render_playbook.py --check
```

The shell file supplies the standalone wrapper. Do not edit the generated standalone document directly.

## Updating skills

Keep the `SKILL.md` body procedural and concise. Put detailed variant guidance in a directly linked reference only when the main workflow does not need it. Validate new or changed skills with the current official skill-creator validator, but never commit a machine-specific validator path. Implementation entry points must route to the root contract/register and shared Build states; pure explanations and read-only reviews remain exempt from code ceremonies.

Before promoting a skill edit, stage a pinned current source, a candidate, and
a no-skill control. Compare positive triggers, near misses, and held-out tasks
with the same inputs, permissions, verifier, and bounded run count. Record skill
presence separately from observed invocation; a skill file in the checkout or
a model-written claim does not establish that it ran. Report outcome quality,
false/missed triggers only from trustworthy activation evidence, and time/cost
only when available. Keep a candidate inactive when the evidence is
unmeasured, incomplete, tied, or regressive. Promotion requires a new
maintainer decision record; a benchmark never promotes behavior by itself.

The current first-party comparison protocol is
[`evals/skill-comparison.md`](evals/skill-comparison.md). The adaptive autonomy
pilot preserves the current defaults and records its missing live signals in
the linked evaluation reports.

The end-to-end campaign validates pinned starter artifacts and runs positive
controls before scoring assigned tasks. Use its dry run to inspect the
workload matrix, then compare against the dated [scorecard](evals/harness-comparison.md).

## Updating initialized-project verification guidance

Keep `$init`, `agent_docs/operations.md`, and `docs/build-contracts.md`
synchronized. Require the initialized project to record its actual launch or
entry point, safe seed/reset, observable result, reproducible outcome check,
and missing infrastructure for relevant web, CLI, or native desktop surfaces.
Do not present a source/unit check as proof of a rendered or native interaction.

## Supporting generated projects

Projects created from Codexicon have independent histories and do not receive automatic updates. Keep `.codexicon.json` limited to real harness integration points and assign project-owned commands/guidance conservatively. Test adoption and update from the prior release: unchanged managed files update, retired unchanged files recoverably remove, local modifications conflict, malformed state fails safely, and no plan mode writes.

Release notes should identify safeguards worth porting and avoid instructions that overwrite project-specific commands, architecture, or accepted decisions. Update schema 1 only compatibly; a provenance or ownership semantic change requires a new schema and migration tests.

