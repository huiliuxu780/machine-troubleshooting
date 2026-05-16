---
name: refrigeration-product-display-error-flow
device_type: 制冷产品
issue_type: 显示异常
source_batch: batch-03
source_file: zip-1/1/GGN_制冷产品故障树_V1.1.pptx
needs_source_confirmation: true
entry_keywords:
  - "制冷产品"
  - "显示异常"
  - "故障代码"
  - "E代码"
  - "E 代码"
  - "异常显示"
  - "显示"
---

# 制冷产品 - 显示异常

## Trigger Keywords

- 制冷产品
- 显示异常
- 故障代码
- E代码
- E 代码
- 异常显示
- 显示

## Flow

```mermaid
flowchart TD
  start["显示异常"]
  n001{"冰箱的显示屏上显示什么？"}
  n002{"14"}
  n003{"提醒"}
  n004["如果经常出现，建议用户联系物业"]
  n005["跳转"]
  n006{"照明灯是否会亮？"}
  n007{"“温区”"}
  n008["“记忆”任意按键，再观察"]
  n009{"当地最近是否连续下雨？"}
  n010["应该是潮湿引起的。建议用干净的抹布擦干面板，再观察使用"]
  n011{"ACC"}
  n012["派工"]
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 -->|14| n003
  n003 -->|提醒| n004
  n004 --> n005
  n005 --> n006
  n006 --> n007
  n007 -->|“温区”| n008
  n008 --> n009
  n009 --> n010
  n010 --> n011
  n011 -->|ACC| n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 11A200000000, 130000000000, 13X600000000, 17E0000000LO, B1A000000000, B1X800000000, B40500000000 | true |

## Source Trace

- Source slide: Slide 10, Slide 2, Slide 21, Slide 22
- Original extracted text: `source-ppts/extracted-text/zip-1_1_GGN_制冷产品故障树_V1.1.md`
- Original generated skill: `machine-troubleshooting-skills/batch-03/refrigeration-product-skill-pack-v1/skills/refrigeration-product-display-error.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
