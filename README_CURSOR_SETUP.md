# Cursor setup for `enterprise-ai-platform`

This package converts the previous Kilo-oriented agent harness into a Cursor-first setup while preserving strict architecture, security, evidence, and workflow discipline.

## What replaces Kilo

| Kilo concept | Cursor equivalent |
|---|---|
| Root agent instructions | `AGENTS.md` |
| Focused project rules | `.cursor/rules/*.mdc` |
| Repeatable agent workflows | `.cursor/skills/*/SKILL.md` |
| Command/file safety gates | `.cursor/hooks.json` + hook script |
| Flexible model choice | Cursor model picker / Auto (plan-dependent) |

`kilo.jsonc` and `.kilo/` are no longer required if Cursor is your only coding agent.

## Install

Copy these into the repository root:

```text
enterprise-ai-platform/
├── AGENTS.md
├── WORKLOG.md
├── REPORT.md
├── .cursor/
│   ├── rules/
│   │   ├── 00-architecture.mdc
│   │   ├── 10-security.mdc
│   │   ├── 20-testing.mdc
│   │   └── 30-context.mdc
│   ├── skills/
│   │   ├── implement-feature/SKILL.md
│   │   ├── fix-bug/SKILL.md
│   │   ├── verify-change/SKILL.md
│   │   └── security-review/SKILL.md
│   ├── hooks/
│   │   └── safety_guard.py
│   └── hooks.json
├── app/
├── tests/
├── docker-compose.yml
└── README.md
```

Keep your existing project `README.md`; do not replace it with this setup guide.

## Cursor behavior

Cursor automatically recognizes root `AGENTS.md`. Project rules under `.cursor/rules/` add focused persistent/scoped guidance. Skills under `.cursor/skills/` provide repeatable multi-step workflows and can be invoked with `/` or attached with `@` in Agent chat. Project hooks can block or require approval for risky shell commands and sensitive file reads.

## First verification prompt

Use this after copying the files:

```text
Read AGENTS.md and all applicable Cursor project rules. Do not edit anything yet.

Inspect this repository and report:
1. whether the actual structure matches the documented architecture;
2. which platform components are implemented, partial, or missing;
3. tenant-isolation, authorization, guardrail, secret, Docker, database, queue, and context-engineering risks;
4. duplicate/conflicting implementation patterns;
5. the next three implementation tasks in priority order.

Use repository evidence only. Mark anything not verified as UNVERIFIED.
```

## Recommended workflows

Use Cursor skills rather than repeating large prompts:

- `/implement-feature` — one bounded feature at a time.
- `/fix-bug` — reproduce, isolate, fix, regression-test.
- `/verify-change` — evidence-based pre-commit verification.
- `/security-review` — tenant/auth/context/secrets/idempotency review.

## Model choice

Do not hard-code a coding model in repository files. Select the model in Cursor's model picker. This keeps model choice flexible and lets you switch without code/config changes. If your Cursor plan provides Auto/Router modes, use a higher-intelligence mode for architecture/security/multi-file changes and a cost/balanced mode for routine edits.

## Hooks

The included hook is deliberately narrow:

- blocks reading real `.env` files (but allows `.env.example`);
- blocks clearly destructive Git/Docker/database commands;
- asks for approval on publishing/deployment-like commands.

It does not replace real RBAC, branch protection, CI policy, database permissions, cloud IAM, or application guardrails.

If your environment does not expose `python` on PATH, update `.cursor/hooks.json` to use the Python executable available in that environment.

## Remove old Kilo-only configuration

After confirming Cursor is loading this setup, you may remove from the project:

```text
kilo.jsonc
.kilo/
```

Do not delete them until the Cursor rules/skills/hooks are visible and working in your workspace.
