---
name: microwave-oven-button-problem-flow
device_type: 微波烤箱
issue_type: 按键问题
source_batch: batch-03
source_file: zip-1/1/GGN_微波烤箱(炉)故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "微波烤箱"
  - "按键问题"
  - "按键"
  - "触摸"
  - "面板"
---

# 微波烤箱 - 按键问题

## Trigger Keywords

- 微波烤箱
- 按键问题
- 按键
- 触摸
- 面板

## Flow

```mermaid
flowchart TD
  start["按键问题"]
  n001{"按键完全没反应还是部分没反应？"}
  n002{"显示屏有没有显示童锁？"}
  n003["可能是按键表面有油污或水渍，建议擦干净后再观察使用"]
  n004{"部分没反应"}
  n005["安排工程师上门检查"]
  n006{"触摸童锁键"}
  n007["秒，解锁后再观察使用"]
  n008["建议联系专业电工检查家里电路"]
  n009{"检查家中其它电源插座是否有电？"}
  n010{"用别的小电器插在微波炉的插座上，看是否有电"}
  n011{"插座没有电"}
  n012{"不加热"}
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 --> n003
  n003 --> n004
  n004 -->|部分没反应| n005
  n005 --> n006
  n006 -->|触摸童锁键| n007
  n007 --> n008
  n008 --> n009
  n009 --> n010
  n010 --> n011
  n011 -->|插座没有电| n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 11A200000000, 131500000320, 17F000000000 | true |

## Source Trace

- Source slide: Slide 11, Slide 2, Slide 3, Slide 4
- Original extracted text: `source-ppts/extracted-text/zip-1_1_GGN_微波烤箱_炉_故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-03/microwave-oven-skill-pack-v1/skills/microwave-oven-button-problem.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
