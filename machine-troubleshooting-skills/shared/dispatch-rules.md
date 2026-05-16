# Dispatch Rules

## Field

Use `action_type: dispatch` when the source flow requires派工.

```yaml
action_type: dispatch
```

## Rules

- Dispatch must be tied to a source decision node.
- Record the symptom, condition, and source node that caused dispatch.
- Do not replace source-required dispatch with general self-help advice.
- If the user rejects dispatch and the PPT has a reject branch, preserve that branch.
