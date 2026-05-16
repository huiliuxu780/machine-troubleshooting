---
name: oven-heating-abnormal-flow
device_type: 烤箱
issue_type: 加热异常
source_batch: batch-04
source_file: zip-1/1/GGN_烤箱产品故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "烤箱"
  - "加热异常"
  - "不加热"
  - "加热慢"
  - "加热过度"
  - "加热不均"
---

# 烤箱 - 加热异常

## Trigger Keywords

- 烤箱
- 加热异常
- 不加热
- 加热慢
- 加热过度
- 加热不均

## Flow

```mermaid
flowchart TD
  start["加热异常"]
  n001{"使用加热功能跳闸吗？"}
  n002["派工"]
  n003{"建议联系物业检查家里的电路是否正常"}
  n004{"ACC"}
  n005{"演示模式？"}
  n006{"取消延时结束功能即可工作"}
  n007{"在线确认指导取消延时结束功能"}
  n008{"取消演示模式"}
  n009{"在线确认指导取消演示模式"}
  n010{"产品断电重启后的"}
  n011{"选择程序后显示屏有显示吗？"}
  n012{"检查家中其它电源插座是否有电？"}
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 --> n003
  n003 --> n004
  n004 -->|ACC| n005
  n005 --> n006
  n006 -->|取消延时结束功能即可工作| n007
  n007 --> n008
  n008 -->|取消演示模式| n009
  n009 --> n010
  n010 -->|产品断电重启后的| n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 11C100000000, 11C1000001XZ, 11C1001713X3, A11000000000, C14000X99000, C1X300000000 | false |

## Source Trace

- Source slide: Slide 2, Slide 3, Slide 4, Slide 5
- Original extracted text: `source-ppts/extracted-text/zip-1_1_GGN_烤箱产品故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-04/oven-skill-pack-v1/skills/oven-heating-abnormal.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
