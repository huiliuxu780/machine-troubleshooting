---
name: blender-noise-flow
device_type: 料理机/手持式搅拌棒
issue_type: 声音问题
source_batch: batch-09
source_file: zip-new-folder/新建文件夹/料理机 V _1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "料理机/手持式搅拌棒"
  - "声音问题"
  - "声音"
  - "噪音"
  - "异响"
  - "振动"
---

# 料理机/手持式搅拌棒 - 声音问题

## Trigger Keywords

- 料理机/手持式搅拌棒
- 声音问题
- 声音
- 噪音
- 异响
- 振动

## Flow

```mermaid
flowchart TD
  start["声音问题"]
  n001{"是电机工作时的嗡嗡声还是其它的声音？"}
  n002{"不工作"}
  n003["生成特殊服务咨询任务"]
  n004{"声音问题"}
  n005["派工"]
  n006["如问题未解决，安排寄修"]
  n007{"插座有电"}
  n008{"使用电吹风等小家电测试一下机器电源插座是否有电？"}
  n009["建议专业的电工或者物业检查家中的电源"]
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 -->|不工作| n003
  n003 --> n004
  n004 -->|声音问题| n005
  n005 --> n006
  n006 --> n007
  n007 -->|插座有电| n008
  n008 --> n009
  n009 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 140000000000 | false |

## Source Trace

- Source slide: Slide 7, Slide 8, Slide 2, Slide 3
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_料理机_V__1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-09/blender-skill-pack-v1/skills/blender-noise.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
