---
name: warming-drawer-router
description: Route 暖碟抽屉 user faults to source-derived child skills.
---

# 暖碟抽屉 Device Router

## Source

```yaml
source_batch: batch-09
source_file: zip-new-folder/新建文件夹/暖碟抽屉V_1.0.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_暖碟抽屉V_1.0.md
conversion_status: partial
```

## Routing Table

| User Signal | Source Keywords | Target Skill |
| --- | --- | --- |
| 不通电 | 不通电, 没电, 无电, 不显示 | `warming-drawer-no-power` |
| 不工作 | 不工作, 不启动, 通电不工作, 无法启动 | `warming-drawer-not-working` |
| 加热异常 | 加热异常, 不加热, 加热慢, 加热过度, 加热不均 | `warming-drawer-heating-abnormal` |
| 门问题 | 门打不开, 门关不上, 门关不严, 门体, 门 | `warming-drawer-door-problem` |
| 照明灯不亮 | 照明灯, 灯不亮, 灯 | `warming-drawer-light-not-working` |

## Fallback

If multiple symptoms are present, first collect the device model, visible error code, power/display state, and the user's highest-priority symptom. If the route is still ambiguous, set `needs_manual_triage: true`.
