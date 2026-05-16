---
name: oven-display-error-flow
device_type: 烤箱
issue_type: 显示异常
source_batch: batch-04
source_file: zip-1/1/GGN_烤箱产品故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "烤箱"
  - "显示异常"
  - "故障代码"
  - "E代码"
  - "E 代码"
  - "异常显示"
  - "显示"
---

# 烤箱 - 显示异常

## Trigger Keywords

- 烤箱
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
  n001{"显示屏或机器操作面板上显示什么内容？"}
  n002{"信号"}
  n003["跳转到“显示"]
  n004{"冰箱上显示什么"}
  n005{"开头的代码"}
  n006{"代码含义"}
  n007["派工"]
  n008{"使用加热功能跳闸吗？"}
  n009{"建议联系物业检查家里的电路是否正常"}
  n010{"ACC"}
  n011{"演示模式？"}
  n012{"取消延时结束功能即可工作"}
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 -->|信号| n003
  n003 --> n004
  n004 --> n005
  n005 -->|开头的代码| n006
  n006 -->|代码含义| n007
  n007 --> n008
  n008 --> n009
  n009 --> n010
  n010 -->|ACC| n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 11C100000000, 11C1000001XZ, 11C1001713X3, 130000000000, 17E000000000, A11000000000, C14000X99000 | true |

## Source Trace

- Source slide: Slide 9, Slide 10, Slide 2, Slide 3
- Original extracted text: `source-ppts/extracted-text/zip-1_1_GGN_烤箱产品故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-04/oven-skill-pack-v1/skills/oven-display-error.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
