---
name: standard-refrigerator-not-working-flow
device_type: 普通冰箱
issue_type: 不工作
source_batch: batch-05
source_file: zip-new-folder/新建文件夹/1.普通冰箱故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "普通冰箱"
  - "不工作"
  - "不启动"
  - "通电不工作"
---

# 普通冰箱 - 不工作

## Trigger Keywords

- 普通冰箱
- 不工作
- 不启动
- 通电不工作

## Flow

```mermaid
flowchart TD
  start["不工作"]
  n001{"是哪个位置的灯不亮（发暗"}
  n002{"中间室"}
  n003{"冰箱的显示屏亮吗？"}
  n004{"机械冰箱跳过此步"}
  n005{"不亮"}
  n006["安排工程师上门检查"]
  n007{"需要配件"}
  n008["跳转"]
  n009{"连接冰箱的电源插座是否有电？"}
  n010{"有电"}
  n011{"随便选择一个其他档位看一下照明灯是否亮起"}
  n012{"是电脑温控的冰箱还是机械温控的冰箱？"}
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
  n010 -->|有电| n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 11A200000000, 160100X51000, 160100X84000, 160100X89000, 160100X95000 | true |

## Source Trace

- Source slide: Slide 9, Slide 2
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_1.普通冰箱故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-05/standard-refrigerator-skill-pack-v1/skills/standard-refrigerator-not-working.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
