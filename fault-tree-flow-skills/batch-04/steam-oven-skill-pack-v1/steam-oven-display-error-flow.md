---
name: steam-oven-display-error-flow
device_type: 蒸箱
issue_type: 显示异常
source_batch: batch-04
source_file: zip-1/1/GGN_蒸箱故障树_V1.1.pptx
needs_source_confirmation: true
entry_keywords:
  - "蒸箱"
  - "显示异常"
  - "故障代码"
  - "E代码"
  - "E 代码"
  - "异常显示"
  - "显示"
---

# 蒸箱 - 显示异常

## Trigger Keywords

- 蒸箱
- 显示异常
- 故障代码
- E代码
- E 代码
- 异常显示
- 显示

## Flow

```mermaid
flowchart TD
  start["显示异常"]
  n001{"机器内部有加热的声音和蒸汽吗？"}
  n002["机器正在工作，当内部温度达到设定温度后，设置的工作时间才会倒计时。建议再观察使用"]
  n003{"通电但不启动"}
  n004["跳转到“显示"]
  n005{"显示屏或机器操作面板上显示什么内容？"}
  n006{"见水箱加水篇"}
  n007["如果是正常的水，需要安排上门检查"]
  n008{"提醒"}
  n009["如提醒除垢或除垢未完成，机器无法工作。建议完成除垢程序"]
  n010{"耗水快、蒸制时进水不止"}
  n011{"提示水箱已满"}
  n012["建议观察使用观察使用"]
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 --> n003
  n003 -->|通电但不启动| n004
  n004 --> n005
  n005 --> n006
  n006 -->|见水箱加水篇| n007
  n007 --> n008
  n008 -->|提醒| n009
  n009 --> n010
  n010 -->|耗水快、蒸制时进水不止| n011
  n011 -->|提示水箱已满| n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 11A200000000, 130000000000, 17E000000000, 17E000000AA5, 17E000000Y06, 17E000000Y29 | true |

## Source Trace

- Source slide: Slide 3, Slide 4, Slide 5, Slide 6
- Original extracted text: `source-ppts/extracted-text/zip-1_1_GGN_蒸箱故障树_V1.1.md`
- Original generated skill: `machine-troubleshooting-skills/batch-04/steam-oven-skill-pack-v1/skills/steam-oven-display-error.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
