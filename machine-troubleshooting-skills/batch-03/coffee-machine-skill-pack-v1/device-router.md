---
name: coffee-machine-router
description: Route 咖啡机 user faults to source-derived child skills.
---

# 咖啡机 Device Router

## Source

```yaml
source_batch: batch-03
source_file: zip-1/1/GGN_家用小电器(咖啡机)故障树_V1.1.pptx
extracted_text: source-ppts/extracted-text/zip-1_1_GGN_家用小电器_咖啡机_故障树_V1.1.md
conversion_status: partial
```

## Routing Table

| User Signal | Source Keywords | Target Skill |
| --- | --- | --- |
| 不通电/无显示 | 不通电, 无显示, No Power | `coffee-machine-no-power` |
| 不出咖啡 | 不出咖啡, No coffee outlet, 没有咖啡出来 | `coffee-machine-no-coffee-output` |
| 检测不到水箱/水 | 检测不到水箱, 检测不到水, 水箱, Water tank empty | `coffee-machine-water-tank-detection` |
| 检测不到咖啡豆 | 检测不到咖啡豆, 添加咖啡豆, Coffee fill quantity | `coffee-machine-coffee-bean-detection` |
| 不出热水 | 不出热水, No water dispensing | `coffee-machine-no-hot-water` |
| 异常显示/灯显 | 异常显示, 灯显, 英文代码, 指示灯闪烁 | `coffee-machine-display-light-error` |
| 清洁 | 清洁, 运行清洁程序, Service Clean | `coffee-machine-cleaning` |
| 除垢 | 除垢, 除钙, Service Descale | `coffee-machine-descaling` |
| 奶泡问题 | 奶泡, 奶泡效果不好, 不出奶泡, 牛奶泡沫不足 | `coffee-machine-milk-foam` |

## Fallback

If multiple symptoms are present, first collect the device model, visible error code, power/display state, and the user's highest-priority symptom. If the route is still ambiguous, set `needs_manual_triage: true`.
