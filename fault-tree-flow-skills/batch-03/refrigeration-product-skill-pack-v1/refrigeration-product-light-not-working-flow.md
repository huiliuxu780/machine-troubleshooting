---
name: refrigeration-product-light-not-working-flow
device_type: 制冷产品
issue_type: 照明灯不亮
source_batch: batch-03
source_file: zip-1/1/GGN_制冷产品故障树_V1.1.pptx
needs_source_confirmation: true
entry_keywords:
  - "制冷产品"
  - "照明灯不亮"
  - "照明灯"
  - "灯不亮"
  - "灯"
---

# 制冷产品 - 照明灯不亮

## Trigger Keywords

- 制冷产品
- 照明灯不亮
- 照明灯
- 灯不亮
- 灯

## Flow

```mermaid
flowchart TD
  start["照明灯不亮"]
  n001{"操作面板上，是否打开了"}
  n002{"按下"}
  n003{"按下电源开关看一下能否通电"}
  n004{"连接冰箱的电源插座有电吗？用小电器（如吹风、给手机充电）检查一下"}
  n005{"有电"}
  n006["安排工程师上门检查"]
  n007{"不方便检查"}
  n008{"联系物业检查家里的电路是否正常"}
  n009["派工"]
  n010{"是哪个位置的灯不亮（发暗"}
  n011{"零度室"}
  n012{"冰箱的显示屏亮吗？"}
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 -->|按下| n003
  n003 --> n004
  n004 --> n005
  n005 -->|有电| n006
  n006 --> n007
  n007 -->|不方便检查| n008
  n008 --> n009
  n009 --> n010
  n010 --> n011
  n011 -->|零度室| n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 11A200000000, 160100X51000, 160100X84000, 160100X89000, 160100X95000, 17O700000000, B1A000000000, B1X800000000, B40500000000 | true |

## Source Trace

- Source slide: Slide 2, Slide 13, Slide 21, Slide 22
- Original extracted text: `source-ppts/extracted-text/zip-1_1_GGN_制冷产品故障树_V1.1.md`
- Original generated skill: `machine-troubleshooting-skills/batch-03/refrigeration-product-skill-pack-v1/skills/refrigeration-product-light-not-working.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
