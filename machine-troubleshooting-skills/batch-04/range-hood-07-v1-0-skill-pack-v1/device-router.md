---
name: range-hood-07-v1-0-router
description: Route 吸油烟机 user faults to source-derived child skills.
---

# 吸油烟机 Device Router

## Source

```yaml
source_batch: batch-04
source_file: zip-new-folder/新建文件夹/07-吸油烟机故障树_V1.0.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_07-吸油烟机故障树_V1.0.md
conversion_status: partial
```

## Routing Table

| User Signal | Source Keywords | Target Skill |
| --- | --- | --- |
| 不通电 | 不通电, 没电, 无电, 不显示 | `range-hood-07-v1-0-no-power` |
| 不工作 | 不工作, 不启动, 通电不工作, 无法启动 | `range-hood-07-v1-0-not-working` |
| 显示异常 | 显示异常, 故障代码, E代码, E 代码, 异常显示, 显示 | `range-hood-07-v1-0-display-error` |
| 声音问题 | 声音, 噪音, 异响, 振动 | `range-hood-07-v1-0-noise` |
| 门问题 | 门打不开, 门关不上, 门关不严, 门体, 门 | `range-hood-07-v1-0-door-problem` |
| 按键问题 | 按键, 触摸, 面板 | `range-hood-07-v1-0-button-problem` |
| 照明灯不亮 | 照明灯, 灯不亮, 灯 | `range-hood-07-v1-0-light-not-working` |
| 清洁/除垢 | 清洁, 除垢, 钙化, 油污 | `range-hood-07-v1-0-cleaning-descaling` |
| 吸力不足 | 吸力, 吸不干净 | `range-hood-07-v1-0-weak-suction` |
| 安装操作 | 安装, 拆卸, 操作指南 | `range-hood-07-v1-0-installation-operation` |

## Fallback

If multiple symptoms are present, first collect the device model, visible error code, power/display state, and the user's highest-priority symptom. If the route is still ambiguous, set `needs_manual_triage: true`.
