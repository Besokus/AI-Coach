# Bug Fix Discipline (RED → GREEN)

## Workflow

1. **RED** — Reproduce: understand the failing behavior, write or identify the failing test
2. **ROOT CAUSE** — Find the actual cause before attempting a fix. State it explicitly
3. **GREEN** — Apply the minimal fix that addresses the root cause
4. **VERIFY** — Confirm existing tests pass, no regressions
5. **IMPROVE** — If coverage gap exists, add regression test

## Rules

- Fix the root cause, not the symptom
- A fix that passes tests but doesn't address the root cause is not done
- If can't reproduce, document the investigation and move on — don't guess-fix
