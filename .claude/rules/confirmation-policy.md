# Confirmation Policy

## Automatic (L0-L2)

Tasks classified as L0, L1, or L2 proceed without pausing for confirmation.

## Confirm Required (L3)

Pause and present a brief plan before acting:

```
## Plan
- Scope: [what files/modules will change]
- Approach: [how you'll do it]
- Risk: [what could break]
```

Wait for approval before proceeding.

## Exceptions

Even for L0-L2, pause if:
- A security-sensitive area is touched (auth, credentials, data deletion)
- The change contradicts an existing ADR
- The user asked to be consulted on this type of change
