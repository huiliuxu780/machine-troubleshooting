---
name: oven-button-problem-flow
device_type: 烤箱
issue_type: 按键问题
source_batch: batch-04
source_file: zip-1/1/GGN_烤箱产品故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "烤箱"
  - "按键问题"
  - "按键"
  - "触摸"
  - "面板"
---

# 烤箱 - 按键问题

## Trigger Keywords

- 烤箱
- 按键问题
- 按键
- 触摸
- 面板

## Flow

```mermaid
flowchart TD
  start["按键问题"]
  n001{"部分型号，关机时童锁不亮，可以按下电源键确认是否开启了童锁"}
  n002{"见下页"}
  n003{"烤箱解除童锁"}
  n004["安排技术员上门检查"]
  n005{"显示屏或机器操作面板上显示什么内容？"}
  n006{"信号"}
  n007["跳转到“显示"]
  n008{"使用加热功能跳闸吗？"}
  n009["派工"]
  n010{"建议联系物业检查家里的电路是否正常"}
  n011{"ACC"}
  n012{"演示模式？"}
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 -->|见下页| n003
  n003 -->|烤箱解除童锁| n004
  n004 --> n005
  n005 --> n006
  n006 -->|信号| n007
  n007 --> n008
  n008 --> n009
  n009 --> n010
  n010 --> n011
  n011 -->|ACC| n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 11C100000000, 11C1000001XZ, 11C1001713X3, 130000000000, 17E000000000, 17F000000000, A11000000000, C14000X99000 | false |

## Source Trace

- Source slide: Slide 7, Slide 9, Slide 2, Slide 3
- Original extracted text: `source-ppts/extracted-text/zip-1_1_GGN_烤箱产品故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-04/oven-skill-pack-v1/skills/oven-button-problem.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
