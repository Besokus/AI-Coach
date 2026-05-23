# Scope Control

## Core Rule

Only modify files directly related to the current task. If a secondary issue is discovered:

| Severity | Action |
|----------|--------|
| Security vulnerability (CRITICAL) | Fix immediately, inform user |
| Bug in same module | Fix if small (< 5 lines), otherwise note for separate task |
| Refactor opportunity | Note for separate task, do not act on it |
| Style / formatting | Leave alone unless part of the task |

## Incidental Fix Rule

If you discover a minor issue while working (typo, stale comment, unused import):
- Fix it if it's in a file you're already editing for the current task
- Don't browse for more — one incidental fix per task max

## Dependencies

- Don't add new dependencies unless required by the task
- If a dependency is needed, explain why in the output
- If unsure, ask
