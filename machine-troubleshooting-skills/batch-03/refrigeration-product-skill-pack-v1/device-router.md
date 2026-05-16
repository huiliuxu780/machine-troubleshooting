---
name: refrigeration-product-router
description: Route 制冷产品 user faults to source-derived child skills.
---

# 制冷产品 Device Router

## Source

```yaml
source_batch: batch-03
source_file: zip-1/1/GGN_制冷产品故障树_V1.1.pptx
extracted_text: source-ppts/extracted-text/zip-1_1_GGN_制冷产品故障树_V1.1.md
conversion_status: partial
```

## Routing Table

| User Signal | Source Keywords | Target Skill |
| --- | --- | --- |
| 不通电 | 不通电, 没电, 无电, 不显示 | `refrigeration-product-no-power` |
| 不工作 | 不工作, 不启动, 通电不工作, 无法启动 | `refrigeration-product-not-working` |
| 不制冷 | 不制冷, 制冷差, 冷藏, 冷冻, 保鲜 | `refrigeration-product-no-cooling` |
| 报警 | 报警, 蜂鸣, 提示音 | `refrigeration-product-alarm` |
| 显示异常 | 显示异常, 故障代码, E代码, E 代码, 异常显示, 显示 | `refrigeration-product-display-error` |
| 声音问题 | 声音, 噪音, 异响, 振动 | `refrigeration-product-noise` |
| 门问题 | 门打不开, 门关不上, 门关不严, 门体, 门 | `refrigeration-product-door-problem` |
| 按键问题 | 按键, 触摸, 面板 | `refrigeration-product-button-problem` |
| 照明灯不亮 | 照明灯, 灯不亮, 灯 | `refrigeration-product-light-not-working` |
| 漏水 | 漏水, 积水, 冷凝水 | `refrigeration-product-water-leak` |
| 配件/附件 | 配件, 附件, 安装到位 | `refrigeration-product-accessory` |

## Fallback

If multiple symptoms are present, first collect the device model, visible error code, power/display state, and the user's highest-priority symptom. If the route is still ambiguous, set `needs_manual_triage: true`.
