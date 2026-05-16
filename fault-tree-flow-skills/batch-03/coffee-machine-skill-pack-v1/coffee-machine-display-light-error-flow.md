---
name: coffee-machine-display-light-error-flow
device_type: 咖啡机
issue_type: 异常显示/灯显
source_batch: batch-03
source_file: zip-1/1/GGN_家用小电器(咖啡机)故障树_V1.1.pptx
needs_source_confirmation: true
entry_keywords:
  - "咖啡机"
  - "异常显示/灯显"
  - "异常显示"
  - "灯显"
  - "英文代码"
  - "指示灯闪烁"
---

# 咖啡机 - 异常显示/灯显

## Trigger Keywords

- 咖啡机
- 异常显示/灯显
- 异常显示
- 灯显
- 英文代码
- 指示灯闪烁

## Flow

```mermaid
flowchart TD
  start["异常显示/灯显"]
  n001["建议断电重启，并将水箱取出重新摆放。如仍不出热水"]
  n002{"显示屏有没有英文代码提示或指示灯闪烁？"}
  n003{"有英文代码显示"}
  n004["跳转异常显示"]
  n005{"水箱已重新摆放"}
  n006["安排工程师上门服务"]
  n007{"看一下"}
  n008{"咖啡豆箱中"}
  n009{"有没有咖啡豆？"}
  n010{"没有咖啡豆"}
  n011{"有咖啡豆"}
  n012["安排工程师上门检查"]
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 --> n003
  n003 -->|有英文代码显示| n004
  n004 --> n005
  n005 -->|水箱已重新摆放| n006
  n006 --> n007
  n007 --> n008
  n008 -->|咖啡豆箱中| n009
  n009 --> n010
  n010 -->|没有咖啡豆| n011
  n011 -->|有咖啡豆| n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 133500000000, 17E000000AA5, 17E000000Y15, 17E000000Y29, 17E000000Y32, A12100000000, A3XK00000000, B1X800000000 | false |

## Source Trace

- Source slide: Slide 5, Slide 2, Slide 3, Slide 4
- Original extracted text: `source-ppts/extracted-text/zip-1_1_GGN_家用小电器_咖啡机_故障树_V1.1.md`
- Original generated skill: `machine-troubleshooting-skills/batch-03/coffee-machine-skill-pack-v1/skills/coffee-machine-display-light-error.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
