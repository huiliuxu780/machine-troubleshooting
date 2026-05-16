---
name: washer-dryer-router
description: Route 洗衣机/洗干一体机 user faults to source-derived child skills.
---

# 洗衣机/洗干一体机 Device Router

## Source

```yaml
source_batch: batch-06
source_file: zip-new-folder/新建文件夹/5.洗衣机、洗干一体机故障树_V1.01.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_5.洗衣机_洗干一体机故障树_V1.01.md
conversion_status: partial
```

## Routing Table

| User Signal | Source Keywords | Target Skill |
| --- | --- | --- |
| 不通电 | 不通电, 没电, 无电, 不显示 | `washer-dryer-no-power` |
| 不工作 | 不工作, 不启动, 通电不工作, 无法启动 | `washer-dryer-not-working` |
| 加热异常 | 加热异常, 不加热, 加热慢, 加热过度, 加热不均 | `washer-dryer-heating-abnormal` |
| 报警 | 报警, 蜂鸣, 提示音 | `washer-dryer-alarm` |
| 显示异常 | 显示异常, 故障代码, E代码, E 代码, 异常显示, 显示 | `washer-dryer-display-error` |
| 声音问题 | 声音, 噪音, 异响, 振动 | `washer-dryer-noise` |
| 门问题 | 门打不开, 门关不上, 门关不严, 门体, 门 | `washer-dryer-door-problem` |
| 按键问题 | 按键, 触摸, 面板 | `washer-dryer-button-problem` |
| 照明灯不亮 | 照明灯, 灯不亮, 灯 | `washer-dryer-light-not-working` |
| 漏水 | 漏水, 积水, 冷凝水 | `washer-dryer-water-leak` |
| 水路/出水问题 | 出水, 不出水, 水量, 水压, 进水, 排水 | `washer-dryer-water-output` |
| 配件/附件 | 配件, 附件, 安装到位 | `washer-dryer-accessory` |

## Fallback

If multiple symptoms are present, first collect the device model, visible error code, power/display state, and the user's highest-priority symptom. If the route is still ambiguous, set `needs_manual_triage: true`.
