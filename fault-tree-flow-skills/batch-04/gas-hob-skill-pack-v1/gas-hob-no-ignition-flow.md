---
name: gas-hob-no-ignition-flow
device_type: 燃气灶
issue_type: 点不着火/点火困难
source_batch: batch-04
source_file: zip-1/1/GGN_燃气灶故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "燃气灶"
  - "点不着火/点火困难"
  - "点不着火"
  - "点火困难"
  - "No ignition"
  - "Ignition problem"
---

# 燃气灶 - 点不着火/点火困难

## Trigger Keywords

- 燃气灶
- 点不着火/点火困难
- 点不着火
- 点火困难
- No ignition
- Ignition problem

## Flow

```mermaid
flowchart TD
  start["点不着火/点火困难"]
  n001{"是点不着火，还是火能点着手一松就熄灭？"}
  n002{"是两边灶头打不着火，还是一边打不着火？"}
  n003["跳转至“保不住火”"]
  n004{"啪啪”声和点火花吗？"}
  n005{"能听到“啪啪”的声音吗？"}
  n006["如果无法判断电源情况，将安排工程师上门检查"]
  n007{"无法确认"}
  n008{"、有点火声和火花"}
  n009{"、有时有，有时没有"}
  n010["安排人员上门检查"]
  n011{"用家中其他电器测试一下机器插座是否有电"}
  n012{"有电"}
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 --> n003
  n003 --> n004
  n004 --> n005
  n005 --> n006
  n006 --> n007
  n007 --> n008
  n008 -->|、有点火声和火花| n009
  n009 -->|、有时有，有时没有| n010
  n010 --> n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 19000000000, C2X100000000, C2X120000000 | false |

## Source Trace

- Source slide: Slide 2, Slide 3, Slide 1, Slide 4
- Original extracted text: `source-ppts/extracted-text/zip-1_1_GGN_燃气灶故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-04/gas-hob-skill-pack-v1/skills/gas-hob-no-ignition.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
