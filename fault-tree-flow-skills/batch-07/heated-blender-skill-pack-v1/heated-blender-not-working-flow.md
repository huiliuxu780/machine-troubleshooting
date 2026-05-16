---
name: heated-blender-not-working-flow
device_type: 加热破壁机
issue_type: 不工作
source_batch: batch-07
source_file: zip-new-folder/新建文件夹/加热破壁机（已完成）V _1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "加热破壁机"
  - "不工作"
  - "不启动"
  - "通电不工作"
---

# 加热破壁机 - 不工作

## Trigger Keywords

- 加热破壁机
- 不工作
- 不启动
- 通电不工作

## Flow

```mermaid
flowchart TD
  start["不工作"]
  n001{"显示什么故障代码？"}
  n002["可能是料理杯未装到指定位置，建议将电源插头拔掉，等待"]
  n003["糊底了。建议将"]
  n004{"已发现糊底"}
  n005["建议再观察"]
  n006{"使用"}
  n007{"这是机器自动触发了过热保护（长时间连续使用工作，电机发热会自动保护）建议等机器冷却后在再使用。同时也检查一下是否有食材（如黄豆…"}
  n008["建议"]
  n009{"1:10"}
  n010["建议食"]
  n011{"材尽量不要漫过刀座平坦的部分"}
  n012["可建议参照"]
  r001["结果：unknown"]
  start --> n001
  n001 --> n002
  n002 --> n003
  n003 --> n004
  n004 -->|已发现糊底| n005
  n005 --> n006
  n006 -->|使用| n007
  n007 --> n008
  n008 --> n009
  n009 -->|1:10| n010
  n010 --> n011
  n011 -->|材尽量不要漫过刀座平坦的部分| n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | unknown | 17E000000000, 17E000000E01, 17E000000E03, 17E000000E04, 17E000000E05, 17E000000E06, A30000000000, A300M7000000, A300M8000000, A50100000000 | false |

## Source Trace

- Source slide: Slide 2, Slide 4, Slide 5, Slide 6
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_加热破壁机_已完成_V__1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-07/heated-blender-skill-pack-v1/skills/heated-blender-not-working.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
