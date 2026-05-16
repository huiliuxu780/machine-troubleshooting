# Batch 02 Global Router

## Device Routes

| Device | Keywords | Target |
| --- | --- | --- |
| 消毒柜 | 消毒柜, 按键, 不工作, 显示异常, E代码 | `disinfection-cabinet-skill-pack-v1/device-router.md` |
| 吸尘器 | 吸尘器, 不工作, 不吸尘, 噪音, 配件 | `vacuum-cleaner-skill-pack-v1/device-router.md` |

## Output Example

```yaml
output:
  target_skill: disinfection-cabinet-button-problem
  variables:
    device_type: "消毒柜"
    issue_type: "按键不响应"
  needs_manual_triage: false
```
