---
name: warming-drawer-door-problem-flow
device_type: 暖碟抽屉
issue_type: 门问题
source_batch: batch-03
source_file: zip-1/1/GGN_暖碟(烹饪)抽屉故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "暖碟抽屉"
  - "门问题"
  - "门打不开"
  - "门关不上"
  - "门关不严"
  - "门体"
  - "门"
---

# 暖碟抽屉 - 门问题

## Trigger Keywords

- 暖碟抽屉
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
  n001{"的任意档位，上面的电源指示灯亮吗？"}
  n002{"电源"}
  n003{"用家中其它小电器测试插座是否通电？"}
  n004["建议找专业的电工上门检查家中电路"]
  n005{"是触摸按键还是旋钮档位的产品"}
  n006{"插座有电"}
  n007["安排工程师上门检查"]
  n008{"检查一下电源插座有没有电？"}
  n009{"电源灯不亮"}
  n010{"电源灯亮"}
  n011["档是关闭加热功能。现在电源指示灯亮，表示机器是正常的，建议再使用观察"]
  n012{"吗？"}
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 -->|电源| n003
  n003 --> n004
  n004 --> n005
  n005 --> n006
  n006 -->|插座有电| n007
  n007 --> n008
  n008 --> n009
  n009 -->|电源灯不亮| n010
  n010 -->|电源灯亮| n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 17E000000Y25, A11000000000 | false |

## Source Trace

- Source slide: Slide 2, Slide 3, Slide 4, Slide 5
- Original extracted text: `source-ppts/extracted-text/zip-1_1_GGN_暖碟_烹饪_抽屉故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-03/warming-drawer-skill-pack-v1/skills/warming-drawer-door-problem.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
