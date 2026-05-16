---
name: heated-blender-noise-flow
device_type: 加热破壁机
issue_type: 声音问题
source_batch: batch-07
source_file: zip-new-folder/新建文件夹/加热破壁机（已完成）V _1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "加热破壁机"
  - "声音问题"
  - "声音"
  - "噪音"
  - "异响"
  - "振动"
---

# 加热破壁机 - 声音问题

## Trigger Keywords

- 加热破壁机
- 声音问题
- 声音
- 噪音
- 异响
- 振动

## Flow

```mermaid
flowchart TD
  start["声音问题"]
  n001{"选择"}
  n002["转速档位越高、食材越大越硬时均会使产品工作声音增大。的产品在保证食材达到"]
  n003{"给最好的食物料理效果"}
  n004["建议再观察使用"]
  n005["登记服务"]
  n006{"使用电吹风等小家电测试一下机器电源插座是否有电？"}
  n007["建议专业的电工或者物业检查家中的电源"]
  n008{"断电重启无效"}
  n009["机器可以正常运行了，建议"]
  n010["再观察"]
  n011["登记服务"]
  n012{"显示屏是完全黑屏还是"}
  r001["结果：acc"]
  start --> n001
  n001 -->|选择| n002
  n002 --> n003
  n003 -->|给最好的食物料理效果| n004
  n004 --> n005
  n005 --> n006
  n006 --> n007
  n007 --> n008
  n008 -->|断电重启无效| n009
  n009 --> n010
  n010 --> n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | acc | 111100000000, 11F000000000, 140000000000, 17E000000000, 17E000000E01, 17E000000E03, 17E000000E04, 17E000000E05, 17E000000E06 | false |

## Source Trace

- Source slide: Slide 7, Slide 2, Slide 3, Slide 4
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_加热破壁机_已完成_V__1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-07/heated-blender-skill-pack-v1/skills/heated-blender-noise.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
