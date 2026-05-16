---
name: egg-beater-beater-attachment-damaged-flow
device_type: 打蛋器
issue_type: 打发桨碰撞/晃动/变形
source_batch: batch-08
source_file: zip-new-folder/新建文件夹/打蛋器（已完成）V _1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "打蛋器"
  - "打发桨碰撞/晃动/变形"
  - "打发桨"
  - "碰撞"
  - "晃动"
  - "变形"
---

# 打蛋器 - 打发桨碰撞/晃动/变形

## Trigger Keywords

- 打蛋器
- 打发桨碰撞/晃动/变形
- 打发桨
- 碰撞
- 晃动
- 变形

## Flow

```mermaid
flowchart TD
  start["打发桨碰撞/晃动/变形"]
  n001{"不工作"}
  n002["完全不运转"]
  n003{"工作"}
  n004["不运转"]
  n005{"使用电吹风等小家电测试一下机器电源插座是否有电"}
  n006{"？"}
  n007{"插座没电"}
  n008{"插座有电"}
  n009["寄修方案：寄整机"]
  n010{"人为损伤折旧换机"}
  n011["建议专业的电工或者物业检查家中的电源"]
  n012{"声音"}
  r001["结果：unknown"]
  start --> n001
  n001 -->|不工作| n002
  n002 --> n003
  n003 -->|工作| n004
  n004 --> n005
  n005 --> n006
  n006 --> n007
  n007 -->|插座没电| n008
  n008 -->|插座有电| n009
  n009 --> n010
  n010 -->|人为损伤折旧换机| n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | unknown | 111100000000, 160100000000 | false |

## Source Trace

- Source slide: Slide 2, Slide 3, Slide 4, Slide 5
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_打蛋器_已完成_V__1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-08/egg-beater-skill-pack-v1/skills/egg-beater-beater-attachment-damaged.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
