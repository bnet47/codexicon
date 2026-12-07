# Clean Codexicon starters

The template repository contains its own development contract, task ledger, historical briefs, checkpoints, and evaluation material. A new project should not inherit that state.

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

From the new project root, run the structural diagnostic and verify the
pre-init harness on your platform:

```bash
python scripts/codexicon.py doctor
python scripts/codexicon.py verify
```

Verification checks starter wiring and documentation, exercises task selection
in a disposable directory, and runs the local credential scan. Start project
work with `$discover`, then use `$init` to connect the lint and test entry
points to the application.
