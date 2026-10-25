# Migration from Kilo Code to Cursor

## Keep

- `AGENTS.md` concept: Cursor supports it directly.
- evidence-before-claims discipline.
- small verified slices.
- strict tenant/security/guardrail rules.
- `WORKLOG.md` and `REPORT.md`.

## Replace

- `kilo.jsonc` -> Cursor project rules, skills, hooks, and editor settings.
- `.kilo/rules/*.md` -> `.cursor/rules/*.mdc`.
- Kilo workflow prompts -> `.cursor/skills/*/SKILL.md`.
- Kilo command permission map -> Cursor hooks for hard safety gates plus normal Cursor approvals.

## Flexible models

No repository model pinning is needed. Choose Cursor models from the model picker. Keep architecture/rules independent of the model provider.

## After migration

1. Open the repository in Cursor.
2. Confirm `AGENTS.md` is recognized.
3. Open Customize -> Rules and confirm project rules appear.
4. Open Customize -> Skills and confirm the four project skills appear.
5. Open Customize -> Hooks and confirm project hooks are enabled.
6. Test a harmless command such as `git status`.
7. Test that a clearly destructive command is blocked by asking Agent to *propose* it in a disposable context; do not run destructive commands manually.
8. Once verified, remove Kilo-only files if Kilo will no longer be used.
