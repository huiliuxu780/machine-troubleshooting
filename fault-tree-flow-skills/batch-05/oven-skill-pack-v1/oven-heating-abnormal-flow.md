---
name: oven-heating-abnormal-flow
device_type: 烤箱
issue_type: 加热异常
source_batch: batch-05
source_file: zip-new-folder/新建文件夹/10-烤箱故障树_V1.0.pptx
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
  n002{"trips"}
  n003["派工"]
  n004["建议"]
  n005{"联系物业检查家里的电路是否正常"}
  n006{"ACC"}
  n007{"演示模式？"}
  n008{"取消延时结束功能即可工作"}
  n009{"在线确认指导取消延时结束功能"}
  n010{"http"}
  n011{"取消演示模式"}
  n012{"在线确认指导"}
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 -->|trips| n003
  n003 --> n004
  n004 --> n005
  n005 --> n006
  n006 -->|ACC| n007
  n007 --> n008
  n008 -->|取消延时结束功能即可工作| n009
  n009 --> n010
  n010 -->|http| n011
  n011 -->|取消演示模式| n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 11C100000000, 11C1000001, 11C1001713X, A11000000000 | false |

## Source Trace

- Source slide: Slide 2, Slide 3, Slide 4, Slide 5
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_10-烤箱故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-05/oven-skill-pack-v1/skills/oven-heating-abnormal.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
