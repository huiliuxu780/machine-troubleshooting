---
name: steam-oven-water-leak-flow
device_type: 蒸箱
issue_type: 漏水
source_batch: batch-04
source_file: zip-1/1/GGN_蒸箱故障树_V1.1.pptx
needs_source_confirmation: true
entry_keywords:
  - "蒸箱"
  - "漏水"
  - "积水"
  - "冷凝水"
---

# 蒸箱 - 漏水

## Trigger Keywords

- 蒸箱
- 漏水
- 积水
- 冷凝水

## Flow

```mermaid
flowchart TD
  start["漏水"]
  n001{"显示屏或机器操作面板上显示什么内容？"}
  n002{"见水箱加水篇"}
  n003["如果是正常的水，需要安排上门检查"]
  n004{"提醒"}
  n005["如提醒除垢或除垢未完成，机器无法工作。建议完成除垢程序"]
  n006{"耗水快、蒸制时进水不止"}
  n007["跳转到“显示"]
  n008{"提示水箱已满"}
  n009["建议观察使用观察使用"]
  n010["安排上门检查"]
  n011{"机器哪个部位有水？"}
  n012{"底部的圆盘内（蒸发皿内"}
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 -->|见水箱加水篇| n003
  n003 --> n004
  n004 -->|提醒| n005
  n005 --> n006
  n006 -->|耗水快、蒸制时进水不止| n007
  n007 --> n008
  n008 -->|提示水箱已满| n009
  n009 --> n010
  n010 --> n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 11A200000000, 130000000000, 1500Q4000000, 17E000000000, 17E000000Y06, 17E000000Y29, A12200000000, A50100000000, A50100163000 | true |

## Source Trace

- Source slide: Slide 4, Slide 7, Slide 2, Slide 3
- Original extracted text: `source-ppts/extracted-text/zip-1_1_GGN_蒸箱故障树_V1.1.md`
- Original generated skill: `machine-troubleshooting-skills/batch-04/steam-oven-skill-pack-v1/skills/steam-oven-water-leak.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
