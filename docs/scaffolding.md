# Clean Codexicon starters

Generate a clean starter from a reviewed Codexicon checkout. GitHub’s template button copies the maintainer source, including its development contract and task ledger.

From a trusted local Codexicon checkout, create a clean starter with:

```bash
python scripts/codexicon.py scaffold /path/to/new-project
```

The command accepts an optional `--source PATH` when the command is run from a different trusted template checkout. Use `--dry-run` to print the exact output allowlist without writing anything.

The target must not already exist, and the command refuses protected targets, symlink sources, and targets inside the source template. It stages the files in a temporary sibling directory and publishes the target only after every allowlisted source has been checked.

The starter carries the reusable Codex configuration, hooks, agent profiles, skills, local manager, security scanner, project command stubs, and workflow documentation. It creates a filtered `.codexicon.json` for the files it carries. The explicit allowlist excludes:

- `SPEC.md` and `TASKS.md`;
- `agent_docs/briefs/`, `agent_docs/plans/`, `agent_docs/sessions/`, receipts, and checkpoint state;
- evaluation records and repository-internal evaluation documents;
- credentials, protected paths, generated output, and local Codex state.

## Starter smoke test

From the new project root, run the structural diagnostic:

```bash
python scripts/codexicon.py doctor
```

Check for zero errors in the diagnostic. Open the new directory in Codex and
run `$discover` to create the project's contract. Then run `$init` to connect
the lint and test commands to the application. After initialization, run
`python scripts/codexicon.py verify` from the new project root.

On the published [v2.11.0 release](https://github.com/bnet47/codexicon/releases/tag/v2.11.0), the clean starter's lint wrapper
references a maintainer validator that the scaffold omits. Use `doctor` for
the pre-init structural check on that release. The
[v2.12.0 release candidate](https://github.com/bnet47/codexicon/blob/fed4af8b4a24a5cf524067bf0b113e56dc6bb3c7/docs/scaffolding.md)
adds working pre-init lint and smoke checks.
