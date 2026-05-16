# Batch 01 Global Router

## Routing Order

1. Match device type.
2. Match issue type.
3. Match source-specific keywords.
4. Route to device router.
5. If no confident match exists, return `needs_manual_triage: true`.

## Device Routes

| Device | Keywords | Target |
| --- | --- | --- |
| 冰箱 | 冰箱, 不制冷, 不通电, 报警, 噪音 | `refrigerator-skill-pack-v1/device-router.md` |
| 暖碟抽屉 | 暖碟抽屉, 抽屉, 不加热, 不工作 | `warming-drawer-skill-pack-v1/device-router.md` |

## Output Example

```yaml
output:
  target_skill: refrigerator-no-cooling
  variables:
    device_type: "冰箱"
    issue_type: "不制冷"
  needs_manual_triage: false
```
