---
name: microwave-oven-door-problem-flow
device_type: 微波烤箱
issue_type: 门问题
source_batch: batch-03
source_file: zip-1/1/GGN_微波烤箱(炉)故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "微波烤箱"
  - "门问题"
  - "门打不开"
  - "门关不上"
  - "门关不严"
  - "门体"
  - "门"
---

# 微波烤箱 - 门问题

## Trigger Keywords

- 微波烤箱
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
  n001["安排工程师上门检查"]
  n002["建议联系专业电工检查家里电路"]
  n003{"检查家中其它电源插座是否有电？"}
  n004{"用别的小电器插在微波炉的插座上，看是否有电"}
  n005{"插座没有电"}
  n006{"不加热"}
  n007["跳转至显示代码"]
  n008{"图标"}
  n009{"看一下显示屏有没有显示故障代码或图标？"}
  n010{"不通电"}
  n011{"弹开"}
  n012{"有程序显示"}
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 --> n003
  n003 --> n004
  n004 --> n005
  n005 -->|插座没有电| n006
  n006 -->|不加热| n007
  n007 --> n008
  n008 -->|图标| n009
  n009 --> n010
  n010 -->|不通电| n011
  n011 -->|弹开| n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 11A200000000, 131500000320, 17E000000ZZ8 | false |

## Source Trace

- Source slide: Slide 2, Slide 3, Slide 10, Slide 4
- Original extracted text: `source-ppts/extracted-text/zip-1_1_GGN_微波烤箱_炉_故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-03/microwave-oven-skill-pack-v1/skills/microwave-oven-door-problem.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
