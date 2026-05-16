---
name: coffee-machine-descaling-flow
device_type: 咖啡机
issue_type: 除垢
source_batch: batch-08
source_file: zip-new-folder/新建文件夹/咖啡机 V_1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "咖啡机"
  - "除垢"
  - "除钙"
  - "Service Descale"
---

# 咖啡机 - 除垢

## Trigger Keywords

- 咖啡机
- 除垢
- 除钙
- Service Descale

## Flow

```mermaid
flowchart TD
  start["除垢"]
  n001{"机器上有什么显示？"}
  n002{"这是提醒需要对机器进行钙化清洁"}
  n003["跳转“异常显示"]
  n004{"无显示"}
  n005["跳转“不通电"]
  n006{"无显示”"}
  n007["可能是运行系统有杂质导致，建议多打几杯后再观察"]
  n008{"如打出来的仍不是咖啡，需要"}
  n009["安排工程师上门"]
  n010["提供机器型号指导"]
  n011{"看一下"}
  n012{"咖啡豆箱中"}
  r001["结果：unknown"]
  start --> n001
  n001 --> n002
  n002 -->|这是提醒需要对机器进行钙化清洁| n003
  n003 --> n004
  n004 -->|无显示| n005
  n005 --> n006
  n006 -->|无显示”| n007
  n007 --> n008
  n008 -->|如打出来的仍不是咖啡，需要| n009
  n009 --> n010
  n010 --> n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | unknown | 17E000000Y29, 17E000000Y32, 17E000000Y33, A12100000000, A3XK00000000, TCC78K751C, TE501803CN, TE515801CN, TE603801CN, TE607803CN, TE711809CN, TE803M09CN, TES50189CN, TES71181CN, TK76K573CN | false |

## Source Trace

- Source slide: Slide 5, Slide 1, Slide 2, Slide 3
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_咖啡机_V_1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-08/coffee-machine-skill-pack-v1/skills/coffee-machine-descaling.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
