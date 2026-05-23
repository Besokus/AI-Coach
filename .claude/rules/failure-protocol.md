# Failure Protocol (2-Strike Escalation)

## When a command fails

1. **Strike 1** — Read the error, diagnose, fix
2. **Strike 2** — If same command fails again with different error, re-read the approach. Consider an alternative approach entirely
3. **Escalate** — If two different approaches both fail, stop and inform the user:
   - What was attempted
   - What failed (error summaries)
   - What alternatives remain (if any)
   - Ask for guidance

## Never

- Retry the same failed command more than twice without changing approach
- Skip a failing command silently
- Use workarounds that leave the system in an inconsistent state
