---
name: coffee-machine-display-light-error-flow
device_type: 咖啡机
issue_type: 异常显示/灯显
source_batch: batch-08
source_file: zip-new-folder/新建文件夹/咖啡机 V_1.0.pptx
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
  n003{"钙化清洁"}
  n004{"有英文代码显示"}
  n005["跳转异常显示"]
  n006{"水箱已重新摆放"}
  n007["安排工程师上门服务"]
  n008{"看一下机器有没有英文代码提示？"}
  n009{"奶泡问题"}
  n010{"没有"}
  n011["建议清洁奶泡发生器再试一下"]
  n012{"不出奶泡"}
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 --> n003
  n003 -->|钙化清洁| n004
  n004 -->|有英文代码显示| n005
  n005 --> n006
  n006 -->|水箱已重新摆放| n007
  n007 --> n008
  n008 --> n009
  n009 -->|奶泡问题| n010
  n010 -->|没有| n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | A1X300000000, B1X800000000 | false |

## Source Trace

- Source slide: Slide 6, Slide 9, Slide 1, Slide 2
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_咖啡机_V_1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-08/coffee-machine-skill-pack-v1/skills/coffee-machine-display-light-error.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
