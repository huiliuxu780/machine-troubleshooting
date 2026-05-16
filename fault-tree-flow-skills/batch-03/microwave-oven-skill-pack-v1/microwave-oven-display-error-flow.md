---
name: microwave-oven-display-error-flow
device_type: 微波烤箱
issue_type: 显示异常
source_batch: batch-03
source_file: zip-1/1/GGN_微波烤箱(炉)故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "微波烤箱"
  - "显示异常"
  - "故障代码"
  - "E代码"
  - "E 代码"
  - "异常显示"
  - "显示"
---

# 微波烤箱 - 显示异常

## Trigger Keywords

- 微波烤箱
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
  n001{"不加热"}
  n002["跳转至显示代码"]
  n003{"图标"}
  n004["安排工程师上门检查"]
  n005{"看一下显示屏有没有显示故障代码或图标？"}
  n006{"不通电"}
  n007{"机器操作面板上显示什么内容？"}
  n008{"产品开启了演示模式"}
  n009{"长按童锁键解锁"}
  n010["跳转到“显示"]
  n011{"冰箱上显示什么"}
  n012{"开头的代码"}
  r001["结果：dispatch"]
  start --> n001
  n001 -->|不加热| n002
  n002 --> n003
  n003 -->|图标| n004
  n004 --> n005
  n005 --> n006
  n006 -->|不通电| n007
  n007 --> n008
  n008 -->|产品开启了演示模式| n009
  n009 -->|长按童锁键解锁| n010
  n010 --> n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 11A200000000, 130000000000, 17E000000000 | true |

## Source Trace

- Source slide: Slide 3, Slide 12, Slide 13, Slide 2
- Original extracted text: `source-ppts/extracted-text/zip-1_1_GGN_微波烤箱_炉_故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-03/microwave-oven-skill-pack-v1/skills/microwave-oven-display-error.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
