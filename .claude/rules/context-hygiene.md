# Context Hygiene

## File Responsibilities

| File | Purpose |
|------|---------|
| `CLAUDE.md` | Entry point: project overview, workflow, architecture, quick start |
| `AGENTS.md` | Project constraints, phase boundaries, commit rules, distributed design requirements |
| `progress.md` | Session-by-session progress log |
| `findings.md` | Architectural findings and design decisions |
| `task_plan.md` | Phase plans and task tracking |
| `.claude/rules/*.md` | Workflow discipline rules (this directory) |
| `docs/agents/*.md` | Issue tracker, triage labels, domain doc consumption rules |

## Cross-Session Recovery

When resuming work after a gap:
1. Read `progress.md` — what was done last session
2. Read `task_plan.md` — what phase is active
3. Read `findings.md` if relevant to the current task
4. Scan `CLAUDE.md` for project overview refresh
5. Read `docs/decisions/` ADRs if the task touches an area with documented decisions
