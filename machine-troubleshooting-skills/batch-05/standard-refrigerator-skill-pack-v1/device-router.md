---
name: standard-refrigerator-router
description: Route 普通冰箱 user faults to source-derived child skills.
---

# 普通冰箱 Device Router

## Source

```yaml
source_batch: batch-05
source_file: zip-new-folder/新建文件夹/1.普通冰箱故障树_V1.0.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_1.普通冰箱故障树_V1.0.md
conversion_status: partial
```

## Routing Table

| User Signal | Source Keywords | Target Skill |
| --- | --- | --- |
| 不通电 | 不通电, 没电, 无电, 不显示 | `standard-refrigerator-no-power` |
| 不工作 | 不工作, 不启动, 通电不工作, 无法启动 | `standard-refrigerator-not-working` |
| 显示异常 | 显示异常, 故障代码, E代码, E 代码, 异常显示, 显示 | `standard-refrigerator-display-error` |
| 门问题 | 门打不开, 门关不上, 门关不严, 门体, 门 | `standard-refrigerator-door-problem` |
| 照明灯不亮 | 照明灯, 灯不亮, 灯 | `standard-refrigerator-light-not-working` |
| 配件/附件 | 配件, 附件, 安装到位 | `standard-refrigerator-accessory` |

## Fallback

If multiple symptoms are present, first collect the device model, visible error code, power/display state, and the user's highest-priority symptom. If the route is still ambiguous, set `needs_manual_triage: true`.
