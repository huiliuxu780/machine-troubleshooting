---
name: steam-oven-light-not-working-flow
device_type: 蒸箱
issue_type: 照明灯不亮
source_batch: batch-04
source_file: zip-1/1/GGN_蒸箱故障树_V1.1.pptx
needs_source_confirmation: true
entry_keywords:
  - "蒸箱"
  - "照明灯不亮"
  - "照明灯"
  - "灯不亮"
  - "灯"
---

# 蒸箱 - 照明灯不亮

## Trigger Keywords

- 蒸箱
- 照明灯不亮
- 照明灯
- 灯不亮
- 灯

## Flow

```mermaid
flowchart TD
  start["照明灯不亮"]
  n001{"按键无反应"}
  n002["机器是正常的，建议再观察使用"]
  n003{"检查家中其它电源插座是否有电？"}
  n004["联系电工或物业检查电路后，再试一下机器"]
  n005["为安排工程师上门服务"]
  n006{"分钟之后在通电"}
  n007["建议再观察使用"]
  n008{"产品是否能工作"}
  n009{"加热"}
  n010["可能是灯故障，安排上门检查"]
  n011{"可以工作"}
  n012["建议断电"]
  r001["结果：dispatch"]
  start --> n001
  n001 -->|按键无反应| n002
  n002 --> n003
  n003 --> n004
  n004 --> n005
  n005 --> n006
  n006 -->|分钟之后在通电| n007
  n007 --> n008
  n008 --> n009
  n009 -->|加热| n010
  n010 --> n011
  n011 -->|可以工作| n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 11A200000000, 160100X51000 | true |

## Source Trace

- Source slide: Slide 2, Slide 14, Slide 15
- Original extracted text: `source-ppts/extracted-text/zip-1_1_GGN_蒸箱故障树_V1.1.md`
- Original generated skill: `machine-troubleshooting-skills/batch-04/steam-oven-skill-pack-v1/skills/steam-oven-light-not-working.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
