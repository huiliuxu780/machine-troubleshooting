---
name: range-hood-cleaning-descaling-flow
device_type: 烟机
issue_type: 清洁/除垢
source_batch: batch-04
source_file: zip-1/1/GGN_烟机产品故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "烟机"
  - "清洁/除垢"
  - "清洁"
  - "除垢"
  - "钙化"
  - "油污"
---

# 烟机 - 清洁/除垢

## Trigger Keywords

- 烟机
- 清洁/除垢
- 清洁
- 除垢
- 钙化
- 油污

## Flow

```mermaid
flowchart TD
  start["清洁/除垢"]
  n001{"滤网有积油"}
  n002{"看一下滤油网上是否有积油？"}
  n003["安排技术人员上门检查"]
  n004["滤网油污太多，会导致烟机吸力减弱，建议将滤网（导烟板）拆下清洗后再使用观察"]
  n005{"吸力问题"}
  n006["提醒：如果是多层复合滤网，建议使用洗碗机高温程序清洗，如果没有洗碗机需使用清洁剂配合高温热水浸泡后彻底清洗"]
  n007{"机器上显示了什么？"}
  n008{"显示异常"}
  n009{"显示自清洁图标"}
  n010["这不是故障，机器正在运行子清洁程序，建议程序结束之后再使用机器"]
  n011{"这个图标在闪烁还是一直显示？"}
  n012["这不是故障，是自清洁提醒，按一下自清洁按键，机器上会出现运行时间，程序结束后，显示会消失"]
  r001["结果：dispatch"]
  start --> n001
  n001 -->|滤网有积油| n002
  n002 --> n003
  n003 --> n004
  n004 --> n005
  n005 -->|吸力问题| n006
  n006 --> n007
  n007 --> n008
  n008 -->|显示异常| n009
  n009 -->|显示自清洁图标| n010
  n010 --> n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 130000000000, 140000000000, B30300000000, B5X100000000 | true |

## Source Trace

- Source slide: Slide 2, Slide 14, Slide 3, Slide 7
- Original extracted text: `source-ppts/extracted-text/zip-1_1_GGN_烟机产品故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-04/range-hood-skill-pack-v1/skills/range-hood-cleaning-descaling.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
