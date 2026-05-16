---
name: coffee-machine-no-power-flow
device_type: 咖啡机
issue_type: 不通电/无显示
source_batch: batch-03
source_file: zip-1/1/GGN_家用小电器(咖啡机)故障树_V1.1.pptx
needs_source_confirmation: true
entry_keywords:
  - "咖啡机"
  - "不通电/无显示"
  - "不通电"
  - "No Power"
---

# 咖啡机 - 不通电/无显示

## Trigger Keywords

- 咖啡机
- 不通电/无显示
- 不通电
- No Power

## Flow

```mermaid
flowchart TD
  start["不通电/无显示"]
  n001{"不出热水"}
  n002{"检查机器的主电源开关是否已经打开？"}
  n003{"主电源没有打开"}
  n004["现在机器未通电所以无法工作。打开电源开关后再"]
  n005["使用观察"]
  n006{"如图"}
  n007{"使用电吹风等小家电测试一下机器电源插座是否有电？"}
  n008{"主电源已打开"}
  n009["安排工程师上门检查"]
  n010["联系物业或者电工处理"]
  n011{"看一下"}
  n012{"咖啡豆箱中"}
  r001["结果：dispatch"]
  start --> n001
  n001 -->|不出热水| n002
  n002 --> n003
  n003 -->|主电源没有打开| n004
  n004 --> n005
  n005 --> n006
  n006 -->|如图| n007
  n007 --> n008
  n008 -->|主电源已打开| n009
  n009 --> n010
  n010 --> n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 133500000000, 17E000000AA5, 17E000000Y15, 17E000000Y29, 17E000000Y32, A12100000000, A3XK00000000 | false |

## Source Trace

- Source slide: Slide 6, Slide 2, Slide 3, Slide 4
- Original extracted text: `source-ppts/extracted-text/zip-1_1_GGN_家用小电器_咖啡机_故障树_V1.1.md`
- Original generated skill: `machine-troubleshooting-skills/batch-03/coffee-machine-skill-pack-v1/skills/coffee-machine-no-power.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
