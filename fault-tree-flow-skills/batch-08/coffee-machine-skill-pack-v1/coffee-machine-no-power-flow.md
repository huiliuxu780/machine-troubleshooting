---
name: coffee-machine-no-power-flow
device_type: 咖啡机
issue_type: 不通电/无显示
source_batch: batch-08
source_file: zip-new-folder/新建文件夹/咖啡机 V_1.0.pptx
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
  n001{"检查机器的主电源开关是否已经打开"}
  n002{"？"}
  n003{"主电源没有打开"}
  n004["现在机器未通电所以无法工作。打开电源开关后再"]
  n005["使用观察"]
  n006{"如图"}
  n007{"使用电吹风等小家电测试一下机器电源插座是否有电？"}
  n008{"主电源已打开"}
  n009{""}
  n010["安排工程师上门"]
  n011{"检查"}
  n012["建议找电工解决线路问题后再使用观察"]
  r001["结果：unknown"]
  start --> n001
  n001 --> n002
  n002 --> n003
  n003 -->|主电源没有打开| n004
  n004 --> n005
  n005 --> n006
  n006 -->|如图| n007
  n007 --> n008
  n008 -->|主电源已打开| n009
  n009 -->|| n010
  n010 --> n011
  n011 -->|检查| n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | unknown | 111100000000, A3XK00000000 | false |

## Source Trace

- Source slide: Slide 7, Slide 1, Slide 2, Slide 3
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_咖啡机_V_1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-08/coffee-machine-skill-pack-v1/skills/coffee-machine-no-power.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
