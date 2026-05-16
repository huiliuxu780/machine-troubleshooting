---
name: range-hood-light-not-working-flow
device_type: 烟机
issue_type: 照明灯不亮
source_batch: batch-04
source_file: zip-1/1/GGN_烟机产品故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "烟机"
  - "照明灯不亮"
  - "照明灯"
  - "灯不亮"
  - "灯"
---

# 烟机 - 照明灯不亮

## Trigger Keywords

- 烟机
- 照明灯不亮
- 照明灯
- 灯不亮
- 灯

## Flow

```mermaid
flowchart TD
  start["照明灯不亮"]
  n001{"照明灯出现了什么问题？"}
  n002{"1."}
  n003{"无法关闭"}
  n004["安排技术人员上门检查"]
  n005{"照明灯是灯泡式的吗？（如图"}
  n006{"有几个灯出现了问题？"}
  n007{"照明灯异常"}
  n008{"亮度减弱"}
  n009{"大部分油烟机的照明灯亮度是可以调节的，长按 照明灯按键，观察一下亮度是否有变化"}
  n010{"照明灯恢复正常"}
  n011{"ACC"}
  n012["派工"]
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 -->|1.| n003
  n003 -->|无法关闭| n004
  n004 --> n005
  n005 --> n006
  n006 --> n007
  n007 -->|照明灯异常| n008
  n008 -->|亮度减弱| n009
  n009 --> n010
  n010 -->|照明灯恢复正常| n011
  n011 -->|ACC| n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 140000000000, 17O000000000, 17O700000000, B30300000000 | true |

## Source Trace

- Source slide: Slide 8, Slide 2, Slide 3, Slide 4
- Original extracted text: `source-ppts/extracted-text/zip-1_1_GGN_烟机产品故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-04/range-hood-skill-pack-v1/skills/range-hood-light-not-working.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
