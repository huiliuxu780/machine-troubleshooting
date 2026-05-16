---
name: built-in-beverage-machine-router
description: Route 嵌饮机 user faults to source-derived child skills.
---

# 嵌饮机 Device Router

## Source

```yaml
source_batch: batch-08
source_file: zip-new-folder/新建文件夹/嵌饮机故障树 V_1.00.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_嵌饮机故障树_V_1.00.md
conversion_status: partial
```

## Routing Table

| User Signal | Source Keywords | Target Skill |
| --- | --- | --- |
| 不通电 | 不通电, 没电, 无电, 不显示 | `built-in-beverage-machine-no-power` |
| 不工作 | 不工作, 不启动, 通电不工作, 无法启动 | `built-in-beverage-machine-not-working` |
| 不制冷 | 不制冷, 制冷差, 冷藏, 冷冻, 保鲜 | `built-in-beverage-machine-no-cooling` |
| 显示异常 | 显示异常, 故障代码, E代码, E 代码, 异常显示, 显示 | `built-in-beverage-machine-display-error` |
| 声音问题 | 声音, 噪音, 异响, 振动 | `built-in-beverage-machine-noise` |
| 按键问题 | 按键, 触摸, 面板 | `built-in-beverage-machine-button-problem` |
| 照明灯不亮 | 照明灯, 灯不亮, 灯 | `built-in-beverage-machine-light-not-working` |
| 水路/出水问题 | 出水, 不出水, 水量, 水压, 进水, 排水 | `built-in-beverage-machine-water-output` |

## Fallback

If multiple symptoms are present, first collect the device model, visible error code, power/display state, and the user's highest-priority symptom. If the route is still ambiguous, set `needs_manual_triage: true`.
