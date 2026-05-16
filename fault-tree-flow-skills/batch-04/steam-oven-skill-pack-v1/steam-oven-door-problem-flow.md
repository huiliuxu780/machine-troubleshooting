---
name: steam-oven-door-problem-flow
device_type: 蒸箱
issue_type: 门问题
source_batch: batch-04
source_file: zip-1/1/GGN_蒸箱故障树_V1.1.pptx
needs_source_confirmation: true
entry_keywords:
  - "蒸箱"
  - "门问题"
  - "门打不开"
  - "门关不上"
  - "门关不严"
  - "门体"
  - "门"
---

# 蒸箱 - 门问题

## Trigger Keywords

- 蒸箱
- 门问题
- 门打不开
- 门关不上
- 门关不严
- 门体
- 门

## Flow

```mermaid
flowchart TD
  start["门问题"]
  n001{"按键无反应"}
  n002["机器是正常的，建议再观察使用"]
  n003{"检查家中其它电源插座是否有电？"}
  n004["联系电工或物业检查电路后，再试一下机器"]
  n005["为安排工程师上门服务"]
  n006{"分钟之后在通电"}
  n007["建议再观察使用"]
  n008{"显示屏或机器操作面板上显示什么内容？"}
  n009{"见水箱加水篇"}
  n010["如果是正常的水，需要安排上门检查"]
  n011{"提醒"}
  n012["如提醒除垢或除垢未完成，机器无法工作。建议完成除垢程序"]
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
  n009 -->|见水箱加水篇| n010
  n010 --> n011
  n011 -->|提醒| n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 11A200000000, 130000000000, 131500000320, 13X600000000, 1500Q4000000, 17E000000000, 17E000000Y06, 17E000000Y29, A12200000000, A50100000000, A50100163000 | true |

## Source Trace

- Source slide: Slide 2, Slide 4, Slide 7, Slide 8
- Original extracted text: `source-ppts/extracted-text/zip-1_1_GGN_蒸箱故障树_V1.1.md`
- Original generated skill: `machine-troubleshooting-skills/batch-04/steam-oven-skill-pack-v1/skills/steam-oven-door-problem.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
