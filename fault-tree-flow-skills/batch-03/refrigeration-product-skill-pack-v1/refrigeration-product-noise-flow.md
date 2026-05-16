---
name: refrigeration-product-noise-flow
device_type: 制冷产品
issue_type: 声音问题
source_batch: batch-03
source_file: zip-1/1/GGN_制冷产品故障树_V1.1.pptx
needs_source_confirmation: true
entry_keywords:
  - "制冷产品"
  - "声音问题"
  - "声音"
  - "噪音"
  - "异响"
  - "振动"
---

# 制冷产品 - 声音问题

## Trigger Keywords

- 制冷产品
- 声音问题
- 声音
- 噪音
- 异响
- 振动

## Flow

```mermaid
flowchart TD
  start["声音问题"]
  n001{"操作面板上，是否打开了"}
  n002{"按下"}
  n003{"按下电源开关看一下能否通电"}
  n004{"连接冰箱的电源插座有电吗？用小电器（如吹风、给手机充电）检查一下"}
  n005{"有电"}
  n006["安排工程师上门检查"]
  n007{"不方便检查"}
  n008{"联系物业检查家里的电路是否正常"}
  n009["派工"]
  n010{"是刚刚开始使用冰箱吗？"}
  n011{"不是，一直在使用"}
  n012{"确认水龙头是否有水"}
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
  n011 -->|不是，一直在使用| n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 11A200000000, 140000000000, 140020000000, 144000000000, B1A000000000, B1X800000000, B40500000000 | true |

## Source Trace

- Source slide: Slide 2, Slide 21, Slide 22, Slide 6
- Original extracted text: `source-ppts/extracted-text/zip-1_1_GGN_制冷产品故障树_V1.1.md`
- Original generated skill: `machine-troubleshooting-skills/batch-03/refrigeration-product-skill-pack-v1/skills/refrigeration-product-noise.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
