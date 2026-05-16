# Batch 01 Global Data Contract

## Skill Fields

```yaml
skill_name: string
device_type: string
issue_type: string
source_batch: batch-01
source_file: string
source_page_or_node: string
entry_keywords: []
applicable_scenarios: []
not_applicable_scenarios: []
required_user_info: []
variables: []
decision_nodes: []
dc_code: string | null
action_type: self_help | acc | dispatch | close | transfer | unknown
video_required: true | false
user_acceptance_required: true | false
needs_source_confirmation: true | false
```

## Coverage Status

Use one of:

- `not_started`
- `partial`
- `converted`
- `blocked`

## Notes

All source-derived fields must preserve original PPT meaning. Ambiguous source data must be marked instead of inferred.
