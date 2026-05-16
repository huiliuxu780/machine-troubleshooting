# Global Data Contract

Every generated child skill emits:

```yaml
target_skill: string
device_type: string
issue_type: string
dc_code: string | null
action_type: self_help | acc | dispatch | close | transfer | unknown
video_required: boolean
variables: object
needs_source_confirmation: boolean
```

`needs_source_confirmation` remains `true` for this generated pass because PPT connector geometry has not been visually validated.
