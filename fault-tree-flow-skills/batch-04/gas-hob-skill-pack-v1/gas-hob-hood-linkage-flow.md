---
name: gas-hob-hood-linkage-flow
device_type: 燃气灶
issue_type: 烟机联动
source_batch: batch-04
source_file: zip-1/1/GGN_燃气灶故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "燃气灶"
  - "烟机联动"
  - "联动功能"
  - "连接配对"
---

# 燃气灶 - 烟机联动

## Trigger Keywords

- 燃气灶
- 烟机联动
- 联动功能
- 连接配对

## Flow

```mermaid
flowchart TD
  start["烟机联动"]
  n001{"之前使用过联动功能吗？"}
  n002{"用户要求在线指导"}
  n003{"暂不涉及"}
  n004["重新建立联动后再尝试。我可以在线为提供指导，也可以参考灶具说明书建立联动"]
  r001["结果：unknown"]
  start --> n001
  n001 --> n002
  n002 -->|用户要求在线指导| n003
  n003 -->|暂不涉及| n004
  n004 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | unknown | 11A2Z4000000 | true |

## Source Trace

- Source slide: Slide 11
- Original extracted text: `source-ppts/extracted-text/zip-1_1_GGN_燃气灶故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-04/gas-hob-skill-pack-v1/skills/gas-hob-hood-linkage.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
