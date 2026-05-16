# DC Code Rules

## Field

Use `dc_code` for all source DC labels.

```yaml
dc_code: "SOURCE_DC_CODE"
```

## Rules

- Preserve the original source code text exactly.
- Use `null` when no DC code is present.
- Use `needs_source_confirmation: true` when a DC mark is visible but unreadable or ambiguous.
- Do not normalize, translate, or merge DC codes unless a separate source mapping exists.
