---
name: oven-display-error-flow
device_type: 烤箱
issue_type: 显示异常
source_batch: batch-05
source_file: zip-new-folder/新建文件夹/10-烤箱故障树_V1.0.pptx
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
  n004{"使用加热功能跳闸吗？"}
  n005{"trips"}
  n006["派工"]
  n007["建议"]
  n008{"联系物业检查家里的电路是否正常"}
  n009{"ACC"}
  n010{"演示模式？"}
  n011{"取消延时结束功能即可工作"}
  n012{"在线确认指导取消延时结束功能"}
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 -->|信号| n003
  n003 --> n004
  n004 --> n005
  n005 -->|trips| n006
  n006 --> n007
  n007 --> n008
  n008 --> n009
  n009 -->|ACC| n010
  n010 --> n011
  n011 -->|取消延时结束功能即可工作| n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 11C100000000, 11C1000001, 11C1001713X, 130000000000, 17E000000000, A11000000000 | false |

## Source Trace

- Source slide: Slide 8, Slide 2, Slide 3, Slide 4
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_10-烤箱故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-05/oven-skill-pack-v1/skills/oven-display-error.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
