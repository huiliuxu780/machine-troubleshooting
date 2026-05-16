---
name: standard-refrigerator-light-not-working-flow
device_type: 普通冰箱
issue_type: 照明灯不亮
source_batch: batch-05
source_file: zip-new-folder/新建文件夹/1.普通冰箱故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "普通冰箱"
  - "照明灯不亮"
  - "照明灯"
  - "灯不亮"
  - "灯"
---

# 普通冰箱 - 照明灯不亮

## Trigger Keywords

- 普通冰箱
- 照明灯不亮
- 照明灯
- 灯不亮
- 灯

## Flow

```mermaid
flowchart TD
  start["照明灯不亮"]
  n001{"是哪个位置的灯不亮（发暗"}
  n002{"中间室"}
  n003{"冰箱的显示屏亮吗？"}
  n004{"机械冰箱跳过此步"}
  n005{"不亮"}
  n006["安排工程师上门检查"]
  n007{"需要配件"}
  n008["跳转"]
  n009{"冰箱的显示屏上显示什么？"}
  n010{"14"}
  n011{"提醒"}
  n012["如果经常出现，建议用户联系物业"]
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 -->|中间室| n003
  n003 --> n004
  n004 -->|机械冰箱跳过此步| n005
  n005 -->|不亮| n006
  n006 --> n007
  n007 -->|需要配件| n008
  n008 --> n009
  n009 --> n010
  n010 -->|14| n011
  n011 -->|提醒| n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 11A200000000, 126000000000, 1260001XZ000, 126100000000, 126200000000, 130000000000, 13X600000000, 160100X51000, 160100X84000, 160100X89000, 160100X95000, 17E0000000LO | true |

## Source Trace

- Source slide: Slide 9, Slide 13, Slide 2, Slide 3
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_1.普通冰箱故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-05/standard-refrigerator-skill-pack-v1/skills/standard-refrigerator-light-not-working.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
