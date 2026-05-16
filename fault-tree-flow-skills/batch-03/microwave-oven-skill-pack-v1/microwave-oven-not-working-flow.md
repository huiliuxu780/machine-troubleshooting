---
name: microwave-oven-not-working-flow
device_type: 微波烤箱
issue_type: 不工作
source_batch: batch-03
source_file: zip-1/1/GGN_微波烤箱(炉)故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "微波烤箱"
  - "不工作"
  - "不启动"
  - "通电不工作"
---

# 微波烤箱 - 不工作

## Trigger Keywords

- 微波烤箱
- 不工作
- 不启动
- 通电不工作

## Flow

```mermaid
flowchart TD
  start["不工作"]
  n001{"不加热"}
  n002["跳转至显示代码"]
  n003{"图标"}
  n004["安排工程师上门检查"]
  n005{"看一下显示屏有没有显示故障代码或图标？"}
  n006{"不通电"}
  n007["建议联系专业电工检查家里电路"]
  n008{"检查家中其它电源插座是否有电？"}
  n009{"用别的小电器插在微波炉的插座上，看是否有电"}
  n010{"插座没有电"}
  n011{"有程序显示"}
  n012["之前只是关闭了显示，建议观察使用，有需要再联系"]
  r001["结果：dispatch"]
  start --> n001
  n001 -->|不加热| n002
  n002 --> n003
  n003 -->|图标| n004
  n004 --> n005
  n005 --> n006
  n006 -->|不通电| n007
  n007 --> n008
  n008 --> n009
  n009 --> n010
  n010 -->|插座没有电| n011
  n011 -->|有程序显示| n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 11A200000000, 131500000320 | false |

## Source Trace

- Source slide: Slide 3, Slide 2, Slide 4
- Original extracted text: `source-ppts/extracted-text/zip-1_1_GGN_微波烤箱_炉_故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-03/microwave-oven-skill-pack-v1/skills/microwave-oven-not-working.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
