---
name: electric-water-heater-display-error-flow
device_type: 电热水器
issue_type: 显示异常
source_batch: batch-09
source_file: zip-new-folder/新建文件夹/电热水器_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "电热水器"
  - "显示异常"
  - "故障代码"
  - "E代码"
  - "E 代码"
  - "异常显示"
  - "显示"
---

# 电热水器 - 显示异常

## Trigger Keywords

- 电热水器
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
  n001{"家里是否停电或者用吹风等小电器试一下插座是否有电"}
  n002{"插座有电"}
  n003{"插座无电"}
  n004["可能是电热水器所在插头出现故障，建议找专业的电工检查处理"]
  n005{"按复位键能通电"}
  n006["这是电热水器的漏电保护功能，可能不小按到漏电实验按钮或瞬时电网干扰导致断电，再观察使用"]
  n007{"按复位键不通电"}
  n008["安排技术"]
  n009{"看一下工作待机灯是红色的吗？"}
  n010{"工作待机灯红色"}
  n011{"工作待机灯绿色"}
  n012["目前机器处于待机状态，按下“工作"]
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 -->|插座有电| n003
  n003 -->|插座无电| n004
  n004 --> n005
  n005 -->|按复位键能通电| n006
  n006 --> n007
  n007 -->|按复位键不通电| n008
  n008 --> n009
  n009 --> n010
  n010 -->|工作待机灯红色| n011
  n011 -->|工作待机灯绿色| n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 1500Q0000000, A11000000000 | false |

## Source Trace

- Source slide: Slide 2, Slide 3, Slide 4, Slide 5
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_电热水器_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-09/electric-water-heater-skill-pack-v1/skills/electric-water-heater-display-error.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
