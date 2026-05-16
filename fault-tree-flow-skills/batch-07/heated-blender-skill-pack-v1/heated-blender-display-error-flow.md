---
name: heated-blender-display-error-flow
device_type: 加热破壁机
issue_type: 显示异常
source_batch: batch-07
source_file: zip-new-folder/新建文件夹/加热破壁机（已完成）V _1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "加热破壁机"
  - "显示异常"
  - "故障代码"
  - "E代码"
  - "E 代码"
  - "异常显示"
  - "显示"
---

# 加热破壁机 - 显示异常

## Trigger Keywords

- 加热破壁机
- 显示异常
- 故障代码
- E代码
- E 代码
- 异常显示
- 显示

## Flow

```mermaid
flowchart TD
  start["显示异常"]
  n001{"使用电吹风等小家电测试一下机器电源插座是否有电？"}
  n002["建议专业的电工或者物业检查家中的电源"]
  n003{"断电重启无效"}
  n004["机器可以正常运行了，建议"]
  n005["再观察"]
  n006["登记服务"]
  n007{"显示屏是完全黑屏还是"}
  n008{"有英文数字显示或跑马灯的显示？"}
  n009{"黑屏"}
  n010{"口感"}
  n011["建议再观察使用"]
  n012{"0120"}
  r001["结果：unknown"]
  start --> n001
  n001 --> n002
  n002 --> n003
  n003 -->|断电重启无效| n004
  n004 --> n005
  n005 --> n006
  n006 --> n007
  n007 --> n008
  n008 --> n009
  n009 -->|黑屏| n010
  n010 -->|口感| n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | unknown | 111100000000, 11F000000000, 17E000000000, 17E000000E01, 17E000000E03, 17E000000E04, 17E000000E05, 17E000000E06, A300M8000000, A50100000000 | false |

## Source Trace

- Source slide: Slide 3, Slide 4, Slide 2, Slide 5
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_加热破壁机_已完成_V__1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-07/heated-blender-skill-pack-v1/skills/heated-blender-display-error.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
