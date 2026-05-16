---
name: coffee-machine-no-coffee-output-flow
device_type: 咖啡机
issue_type: 不出咖啡
source_batch: batch-03
source_file: zip-1/1/GGN_家用小电器(咖啡机)故障树_V1.1.pptx
needs_source_confirmation: true
entry_keywords:
  - "咖啡机"
  - "不出咖啡"
  - "No coffee outlet"
  - "没有咖啡出来"
---

# 咖啡机 - 不出咖啡

## Trigger Keywords

- 咖啡机
- 不出咖啡
- No coffee outlet
- 没有咖啡出来

## Flow

```mermaid
flowchart TD
  start["不出咖啡"]
  n001{"机器上有什么显示？"}
  n002{"这是提醒需要对机器进行除垢操作"}
  n003["跳转“异常显示"]
  n004{"其它显示"}
  n005["跳转“不通电"]
  n006{"无显示”"}
  n007["提供机器型号指导"]
  n008{"看一下"}
  n009{"咖啡豆箱中"}
  n010{"有没有咖啡豆？"}
  n011{"没有咖啡豆"}
  n012{"有咖啡豆"}
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 -->|这是提醒需要对机器进行除垢操作| n003
  n003 --> n004
  n004 -->|其它显示| n005
  n005 --> n006
  n006 -->|无显示”| n007
  n007 --> n008
  n008 --> n009
  n009 -->|咖啡豆箱中| n010
  n010 --> n011
  n011 -->|没有咖啡豆| n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 133500000000, 17E000000AA5, 17E000000Y15, 17E000000Y29, 17E000000Y32, A12100000000, A3XK00000000, B1X800000000 | false |

## Source Trace

- Source slide: Slide 4, Slide 2, Slide 3, Slide 5
- Original extracted text: `source-ppts/extracted-text/zip-1_1_GGN_家用小电器_咖啡机_故障树_V1.1.md`
- Original generated skill: `machine-troubleshooting-skills/batch-03/coffee-machine-skill-pack-v1/skills/coffee-machine-no-coffee-output.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
