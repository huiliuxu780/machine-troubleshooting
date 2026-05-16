---
name: steam-oven-no-power-flow
device_type: 蒸箱
issue_type: 不通电
source_batch: batch-04
source_file: zip-1/1/GGN_蒸箱故障树_V1.1.pptx
needs_source_confirmation: true
entry_keywords:
  - "蒸箱"
  - "不通电"
  - "没电"
  - "不显示"
---

# 蒸箱 - 不通电

## Trigger Keywords

- 蒸箱
- 不通电
- 没电
- 不显示

## Flow

```mermaid
flowchart TD
  start["不通电"]
  n001{"水箱装满水还显示吗？"}
  n002{"如果使用的不是自来水"}
  n003["矿物质水，机器可能会检测不到有水，建议使用自来水"]
  n004{"别担心，只是水箱需要加水了"}
  n005["建议客户观察使用"]
  n006{"恢复"}
  n007["派工"]
  n008{"按键无反应"}
  n009["机器是正常的，建议再观察使用"]
  n010{"检查家中其它电源插座是否有电？"}
  n011["联系电工或物业检查电路后，再试一下机器"]
  n012["为安排工程师上门服务"]
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 -->|如果使用的不是自来水| n003
  n003 --> n004
  n004 -->|别担心，只是水箱需要加水了| n005
  n005 --> n006
  n006 -->|恢复| n007
  n007 --> n008
  n008 -->|按键无反应| n009
  n009 --> n010
  n010 --> n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 11A200000000, 130000000000, 17E000000000, 17E000000AA5, 17E000000Y06, 17E000000Y29 | true |

## Source Trace

- Source slide: Slide 6, Slide 2, Slide 3, Slide 4
- Original extracted text: `source-ppts/extracted-text/zip-1_1_GGN_蒸箱故障树_V1.1.md`
- Original generated skill: `machine-troubleshooting-skills/batch-04/steam-oven-skill-pack-v1/skills/steam-oven-no-power.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
