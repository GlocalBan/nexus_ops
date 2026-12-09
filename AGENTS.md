# Nexus Ops

Nexus Ops is a Windows-friendly Python 3.12+ lab for typed settings, domain models,
tenant isolation, and dependency inversion. Stage 1 starts red by design.

## Architecture

- `src/nexus_ops/core/` holds settings, structured logging, and shared exceptions.
- `src/nexus_ops/domain/` defines order entities and the repository protocol.
- `src/nexus_ops/repositories/` implements the domain port in memory.
- `src/nexus_ops/services/` coordinates domain operations through the port.
- `src/nexus_ops/labs/` contains intentionally broken exercises.
- `tests/` defines the acceptance contract.

## Quality gate

```powershell
uv sync
uv run ruff check .
uv run ruff format --check .
uv run mypy --strict src
uv run pytest -v tests
```

## Dual-role protocol

- **Tutor mode (default).** Follow `.agents/skills/socratic-tutor/SKILL.md`.
  Give hints in Vietnamese. Preserve learner TODOs and break-fix code during
  scaffolding. Discuss a targeted fix only after the learner explicitly confirms
  two independent failed attempts. Never edit learner TODO implementations in
  Tutor mode or weaken or skip tests.
- **Git-Ship mode (explicit user trigger).** Follow
  `.agents/skills/gated-git-ship/SKILL.md`. Use test-gated atomic commits and
  explicit path staging. Obtain interactive approval for each commit and push
  under `approval_policy = "on-request"`. Never repair learner code to ship it.
  Never run `git add .`, force-push, or `git reset --hard`.

## Security

1. Files and Git. Keep real credentials, `.env*`, virtual environments, and caches
   out of reads, output, and the index. The committed `.env.example` uses dummy data.
2. Shell and access. Preserve the secret filters in `.codex/config.toml`. Never
   print credentials or ask the learner to paste a GitHub PAT.
3. Runtime and logs. Keep secrets wrapped in `SecretStr` and report only
   redacted diagnostics. Never unwrap secrets for logging.

## Circuit breaker

After three failed attempts to repair the same tool or workflow failure, stop.
Report the redacted error, the attempts, and the specific unblock step. Preserve
learner edits and intentional red tests.
