---
name: combi-microwave-steam-oven-heating-abnormal-flow
device_type: 微蒸烤三合一
issue_type: 加热异常
source_batch: batch-06
source_file: zip-new-folder/新建文件夹/16-微蒸烤（三合一）故障树_V_1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "微蒸烤三合一"
  - "加热异常"
  - "不加热"
  - "加热慢"
  - "加热过度"
  - "加热不均"
---

# 微蒸烤三合一 - 加热异常

## Trigger Keywords

- 微蒸烤三合一
- 加热异常
- 不加热
- 加热慢
- 加热过度
- 加热不均

## Flow

```mermaid
flowchart TD
  start["加热异常"]
  n001{"不通电"}
  n002["安排工程师上门检查"]
  n003["建议联系专业电工检查家里电路"]
  n004{"检查家中其它电源插座是否有电？"}
  n005{"插座没有电"}
  n006{"是第一次使用吗？"}
  n007{"不加热"}
  n008["跳转至显示代码"]
  n009{"显示屏有没有显示"}
  n010{"00:40"}
  n011{"？"}
  n012{"看一下显示屏有没有显示故障代码或图标？"}
  r001["结果：dispatch"]
  start --> n001
  n001 -->|不通电| n002
  n002 --> n003
  n003 --> n004
  n004 --> n005
  n005 -->|插座没有电| n006
  n006 --> n007
  n007 -->|不加热| n008
  n008 --> n009
  n009 --> n010
  n010 -->|00:40| n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, A30A00000000, A30CN4000000, C11000000370, C11100000000, C31000000000 | true |

## Source Trace

- Source slide: Slide 2, Slide 3, Slide 4, Slide 5
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_16-微蒸烤_三合一_故障树_V_1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-06/combi-microwave-steam-oven-skill-pack-v1/skills/combi-microwave-steam-oven-heating-abnormal.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
