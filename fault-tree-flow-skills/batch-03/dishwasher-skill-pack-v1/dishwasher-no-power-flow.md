---
name: dishwasher-no-power-flow
device_type: 洗碗机
issue_type: 不通电
source_batch: batch-03
source_file: zip-1/1/GGN_洗碗机产品故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "洗碗机"
  - "不通电"
  - "没电"
  - "不显示"
---

# 洗碗机 - 不通电

## Trigger Keywords

- 洗碗机
- 不通电
- 没电
- 不显示

## Flow

```mermaid
flowchart TD
  start["不通电"]
  n001{"插座有电"}
  n002{"确认电源插头已完全插入插座中后，按一下机器电源开关键，看一下显示屏"}
  n003{"指示灯是否亮起？"}
  n004{"跳闸"}
  n005{"插座无电"}
  n006{"是否跳闸了？建议用有电的接线板试一下机器，如机器通电了，那需要找物业检修墙上的电源插座。如果机器仍不通电，再联系安排工程师上门…"}
  n007{"显示屏"}
  n008{"指示灯亮起来说明机器是通电的，选好程序按下开始按键，确认机器是否正常工作"}
  n009{"不亮"}
  n010["派工"]
  n011{"试下机器电源插座是否有电呢？"}
  n012{"机器仍不工作"}
  r001["结果：dispatch"]
  start --> n001
  n001 -->|插座有电| n002
  n002 --> n003
  n003 --> n004
  n004 -->|跳闸| n005
  n005 -->|插座无电| n006
  n006 --> n007
  n007 -->|显示屏| n008
  n008 --> n009
  n009 -->|不亮| n010
  n010 --> n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 11A200000000, 11C100000000, 11F000000000, 160100112000, 16B400XQ3000, 17E000000000, 690100000000, 690200000000, 6902I7000000, 6902R3000000, 6902Y4000000, 6902Y5000000, 693000000000, 694200000000, 698A00000000, A23100000000 | true |

## Source Trace

- Source slide: Slide 3, Slide 2, Slide 17, Slide 23
- Original extracted text: `source-ppts/extracted-text/zip-1_1_GGN_洗碗机产品故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-03/dishwasher-skill-pack-v1/skills/dishwasher-no-power.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
