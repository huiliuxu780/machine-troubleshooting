---
name: gas-hob-display-error-flow
device_type: 燃气灶
issue_type: 显示异常
source_batch: batch-04
source_file: zip-1/1/GGN_燃气灶故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "燃气灶"
  - "显示异常"
  - "故障代码"
---

# 燃气灶 - 显示异常

## Trigger Keywords

- 燃气灶
- 显示异常
- 故障代码

## Flow

```mermaid
flowchart TD
  start["显示异常"]
  n001{"有没有选择功率"}
  n002{"档位？"}
  n003{"看一下锅具大小是否合适，并且锅底是通磁的？"}
  n004{"提醒"}
  n005{"锅具确认是合适的"}
  n006{"选择功率"}
  n007["档位之后机器才能工作，建议再观察使用"]
  n008{"机器上有什么显示吗？"}
  n009["安排人员上门检查"]
  n010{"有无故障代码"}
  n011["转到显示异常"]
  n012{"是否开启演示模式"}
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 --> n003
  n003 --> n004
  n004 -->|提醒| n005
  n005 --> n006
  n006 -->|选择功率| n007
  n007 --> n008
  n008 --> n009
  n009 --> n010
  n010 -->|有无故障代码| n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 11F000000000, 130000000000, 17E00000000E, 17E0000000E2, 19000000000, C2X100000000, C2X120000000 | true |

## Source Trace

- Source slide: Slide 17, Slide 20, Slide 1, Slide 2
- Original extracted text: `source-ppts/extracted-text/zip-1_1_GGN_燃气灶故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-04/gas-hob-skill-pack-v1/skills/gas-hob-display-error.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
