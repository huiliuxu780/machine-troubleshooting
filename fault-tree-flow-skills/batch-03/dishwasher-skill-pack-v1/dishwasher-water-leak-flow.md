---
name: dishwasher-water-leak-flow
device_type: 洗碗机
issue_type: 漏水
source_batch: batch-03
source_file: zip-1/1/GGN_洗碗机产品故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "洗碗机"
  - "漏水"
  - "积水"
  - "冷凝水"
---

# 洗碗机 - 漏水

## Trigger Keywords

- 洗碗机
- 漏水
- 积水
- 冷凝水

## Flow

```mermaid
flowchart TD
  start["漏水"]
  n001{"看见什么地方发生的漏水？"}
  n002["建议联系物业或找专业的管道疏通人员上门处理"]
  n003["建议先"]
  n004{"然后再打开水龙头看一下还漏不漏"}
  n005{"水龙头与墙体连接处"}
  n006{"检查一下下水管有没有堵塞？"}
  n007{"下水堵塞"}
  n008{"门体、门缝漏水"}
  n009["派工"]
  n010{"可用干纸巾擦一下进水管和水龙头连接处检查是否漏水"}
  n011{"已拧紧，仍然漏水"}
  n012{"水龙头和进水管连接处漏水"}
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 --> n003
  n003 --> n004
  n004 --> n005
  n005 -->|水龙头与墙体连接处| n006
  n006 --> n007
  n007 -->|下水堵塞| n008
  n008 -->|门体、门缝漏水| n009
  n009 --> n010
  n010 --> n011
  n011 -->|已拧紧，仍然漏水| n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 17E000000000, A11000000000, A23100000000, A233C4000000, A50000X81000, A50100000000, A501001A0000, A501001Y7000, A50100X36000, A50100X69000, A50100X81000 | true |

## Source Trace

- Source slide: Slide 2, Slide 6, Slide 23, Slide 7
- Original extracted text: `source-ppts/extracted-text/zip-1_1_GGN_洗碗机产品故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-03/dishwasher-skill-pack-v1/skills/dishwasher-water-leak.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
