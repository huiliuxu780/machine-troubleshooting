---
name: range-hood-display-error-flow
device_type: 烟机
issue_type: 显示异常
source_batch: batch-04
source_file: zip-1/1/GGN_烟机产品故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "烟机"
  - "显示异常"
  - "故障代码"
  - "E代码"
  - "E 代码"
  - "异常显示"
  - "显示"
---

# 烟机 - 显示异常

## Trigger Keywords

- 烟机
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
  n001{"机器上显示了什么？"}
  n002{"显示异常"}
  n003{"显示自清洁图标"}
  n004["这不是故障，机器正在运行子清洁程序，建议程序结束之后再使用机器"]
  n005{"这个图标在闪烁还是一直显示？"}
  n006["这不是故障，是自清洁提醒，按一下自清洁按键，机器上会出现运行时间，程序结束后，显示会消失"]
  n007["安排技术人员上门检查"]
  n008{"有声音的信号问题"}
  n009["跳转到“显示"]
  n010{"自清洁"}
  n011["自清洁通过电加热溶解，在高温下均匀融化内部油污。 油烟机风机累计运转"]
  n012{"滤网有积油"}
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 -->|显示异常| n003
  n003 -->|显示自清洁图标| n004
  n004 --> n005
  n005 --> n006
  n006 --> n007
  n007 --> n008
  n008 -->|有声音的信号问题| n009
  n009 --> n010
  n010 -->|自清洁| n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 130000000000, 140000000000, B30300000000 | true |

## Source Trace

- Source slide: Slide 14, Slide 2, Slide 3, Slide 4
- Original extracted text: `source-ppts/extracted-text/zip-1_1_GGN_烟机产品故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-04/range-hood-skill-pack-v1/skills/range-hood-display-error.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
