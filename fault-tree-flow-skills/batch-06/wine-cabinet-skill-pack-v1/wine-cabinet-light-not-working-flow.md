---
name: wine-cabinet-light-not-working-flow
device_type: 酒柜
issue_type: 照明灯不亮
source_batch: batch-06
source_file: zip-new-folder/新建文件夹/4.酒柜故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "酒柜"
  - "照明灯不亮"
  - "照明灯"
  - "灯不亮"
  - "灯"
---

# 酒柜 - 照明灯不亮

## Trigger Keywords

- 酒柜
- 照明灯不亮
- 照明灯
- 灯不亮
- 灯

## Flow

```mermaid
flowchart TD
  start["照明灯不亮"]
  n001{"酒柜是刚通电使用还"}
  n002{"是已经使用一段时间了？"}
  n003{"刚通电使用"}
  n004["建议你再观察"]
  n005{"酒柜的门是关好的吗？"}
  n006{"门是关好的"}
  n007{"温度，所以会一直工作"}
  n008["建议"]
  n009["关好后再观察"]
  n010{"在此之前是否一次放入大量的酒品？"}
  n011{"没有放入大量酒品"}
  n012{"最近有频繁开关酒柜门吗？"}
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 --> n003
  n003 -->|刚通电使用| n004
  n004 --> n005
  n005 --> n006
  n006 -->|门是关好的| n007
  n007 -->|温度，所以会一直工作| n008
  n008 --> n009
  n009 --> n010
  n010 --> n011
  n011 -->|没有放入大量酒品| n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 160100X51000, 160100X84000, 17O700000000, A12200000000, A50100000000, B2C200000000, B42000000000 | false |

## Source Trace

- Source slide: Slide 2, Slide 7, Slide 8, Slide 11
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_4.酒柜故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-06/wine-cabinet-skill-pack-v1/skills/wine-cabinet-light-not-working.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
