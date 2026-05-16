# ACC Rules

## Field

Use `action_type: acc` when the source flow requires ACC handling.

```yaml
action_type: acc
```

## Rules

- ACC must come from a source node or approved mapping.
- If ACC depends on user acceptance, record `user_acceptance_required: true`.
- If ACC and dispatch are both possible, preserve the source branch condition that separates them.
