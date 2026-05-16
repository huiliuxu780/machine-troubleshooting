---
name: blender-no-power-flow
device_type: 料理机/手持式搅拌棒
issue_type: 不通电
source_batch: batch-09
source_file: zip-new-folder/新建文件夹/料理机 V _1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "料理机/手持式搅拌棒"
  - "不通电"
  - "没电"
  - "不显示"
---

# 料理机/手持式搅拌棒 - 不通电

## Trigger Keywords

- 料理机/手持式搅拌棒
- 不通电
- 没电
- 不显示

## Flow

```mermaid
flowchart TD
  start["不通电"]
  n001{"插座有电"}
  n002{"使用电吹风等小家电测试一下机器电源插座是否有电？"}
  n003["建议专业的电工或者物业检查家中的电源"]
  n004["生成特殊服务咨询任务"]
  n005["建议专业的电工或者物业检查家中电源"]
  n006["跳转至“"]
  n007{"使用电吹风等小家电测试一下机器电源插座是否有电"}
  n008{"？"}
  n009{"不通电"}
  n010{"档位已选择，没有声音"}
  n011["将档位调至"]
  n012{"档，有没有电机工作的声音？"}
  r001["结果：unknown"]
  start --> n001
  n001 -->|插座有电| n002
  n002 --> n003
  n003 --> n004
  n004 --> n005
  n005 --> n006
  n006 --> n007
  n007 --> n008
  n008 --> n009
  n009 -->|不通电| n010
  n010 -->|档位已选择，没有声音| n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | unknown | 111100000000 | false |

## Source Trace

- Source slide: Slide 3, Slide 2, Slide 4, Slide 5
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_料理机_V__1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-09/blender-skill-pack-v1/skills/blender-no-power.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
