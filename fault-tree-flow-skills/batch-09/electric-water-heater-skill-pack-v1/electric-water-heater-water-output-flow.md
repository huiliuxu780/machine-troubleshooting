---
name: electric-water-heater-water-output-flow
device_type: 电热水器
issue_type: 水路/出水问题
source_batch: batch-09
source_file: zip-new-folder/新建文件夹/电热水器_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "电热水器"
  - "水路/出水问题"
  - "出水"
  - "不出水"
  - "水量"
  - "水压"
  - "进水"
  - "排水"
---

# 电热水器 - 水路/出水问题

## Trigger Keywords

- 电热水器
- 水路/出水问题
- 出水
- 不出水
- 水量
- 水压
- 进水
- 排水

## Flow

```mermaid
flowchart TD
  start["水路/出水问题"]
  n001{"漏水位置在哪里？"}
  n002{"泄压阀漏水"}
  n003{"看一下泄压阀是滴水还是水流不断？"}
  n004{"滴水"}
  n005["关闭机器进水阀门，安排技术人员上门检查"]
  n006{"操作"}
  n007["派工并记录具体漏水位置"]
  n008{"在机身左侧还是右侧漏水？"}
  n009{"提醒"}
  n010["自来水压力过大时，会一直滴水，建议用户优先联系"]
  n011{"电热水器有没有加热到"}
  n012{"60"}
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 -->|泄压阀漏水| n003
  n003 --> n004
  n004 -->|滴水| n005
  n005 --> n006
  n006 -->|操作| n007
  n007 --> n008
  n008 --> n009
  n009 -->|提醒| n010
  n010 --> n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | A30300000000, A303U2000000, A50100000000 | false |

## Source Trace

- Source slide: Slide 8, Slide 6, Slide 7, Slide 16
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_电热水器_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-09/electric-water-heater-skill-pack-v1/skills/electric-water-heater-water-output.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
