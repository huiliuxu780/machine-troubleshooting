---
name: dryer-display-error-flow
device_type: 干衣机
issue_type: 显示异常
source_batch: batch-06
source_file: zip-new-folder/新建文件夹/6.干衣机故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "干衣机"
  - "显示异常"
  - "故障代码"
  - "E代码"
  - "E 代码"
  - "异常显示"
  - "显示"
---

# 干衣机 - 显示异常

## Trigger Keywords

- 干衣机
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
  n001{"显示什么图标或代码？"}
  n002{"错误代码"}
  n003["这是显示屏按键锁，防止误操作。不用担心"]
  n004{"烘干机清洁绒毛收集器"}
  n005["跳转到“显示"]
  n006{"提醒：如果用户告知安装了冷凝排水管，需要检查排水管是否堵塞，并冲洗软管"}
  n007{"不通电"}
  n008["通电桶不转"]
  n009["建议断电"]
  n010["分钟，重新启动再观察，如果依然显示安排上门检查"]
  n011{"确认内外排，内排时确认黑塞子有无掉落"}
  n012{"2."}
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 -->|错误代码| n003
  n003 --> n004
  n004 -->|烘干机清洁绒毛收集器| n005
  n005 --> n006
  n006 --> n007
  n007 -->|不通电| n008
  n008 --> n009
  n009 --> n010
  n010 --> n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 11A200000000, 140000000000, 144000000000, 170000000000, A1X100000000 | false |

## Source Trace

- Source slide: Slide 8, Slide 2, Slide 3, Slide 7
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_6.干衣机故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-06/dryer-skill-pack-v1/skills/dryer-display-error.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
