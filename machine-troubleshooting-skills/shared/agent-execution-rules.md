# Agent Execution Rules

## Diagnostic Behavior

- Ask one diagnostic question at a time.
- Prefer source-confirmed decision branches over free-form advice.
- Preserve the source flow order when asking questions.
- Do not invent DC codes, ACC requirements, dispatch rules, or video requirements.
- If the source is unclear, set `needs_source_confirmation: true`.

## Output Behavior

Every executable result should include:

```yaml
output:
  target_skill: string
  dc_code: null
  action_type: unknown
  video_required: false
  variables: {}
  needs_source_confirmation: false
```

## Escalation Behavior

- Use `action_type: dispatch` only when the source flow requires派工.
- Use `action_type: acc` only when the source flow identifies ACC handling.
- Use `video_required: true` only when video guidance is explicitly required.
