---
name: coffee-machine-coffee-bean-detection-flow
device_type: 咖啡机
issue_type: 检测不到咖啡豆
source_batch: batch-03
source_file: zip-1/1/GGN_家用小电器(咖啡机)故障树_V1.1.pptx
needs_source_confirmation: true
entry_keywords:
  - "咖啡机"
  - "检测不到咖啡豆"
  - "添加咖啡豆"
  - "Coffee fill quantity"
---

# 咖啡机 - 检测不到咖啡豆

## Trigger Keywords

- 咖啡机
- 检测不到咖啡豆
- 添加咖啡豆
- Coffee fill quantity

## Flow

```mermaid
flowchart TD
  start["检测不到咖啡豆"]
  n001{"看一下"}
  n002{"咖啡豆箱中"}
  n003{"有没有咖啡豆？"}
  n004{"没有咖啡豆"}
  n005{"有咖啡豆"}
  n006["安排工程师上门检查"]
  n007["可能是咖啡豆含油量高，导致检测不到咖啡豆。建议更换低油的咖啡豆或者手动搅拌一下咖啡豆，再重新尝试打咖啡"]
  n008["这表示需要添加咖啡豆，添加咖啡豆后再观察使用"]
  n009{"不出热水"}
  n010["如果是首次使用，并且添加了咖啡豆，直接派工"]
  n011{"水箱中是否有足够的水？"}
  n012{"操作"}
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 -->|咖啡豆箱中| n003
  n003 --> n004
  n004 -->|没有咖啡豆| n005
  n005 -->|有咖啡豆| n006
  n006 --> n007
  n007 --> n008
  n008 --> n009
  n009 -->|不出热水| n010
  n010 --> n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 133500000000, 17E000000AA5, 17E000000Y15, 17E000000Y29, 17E000000Y32, A12100000000, A3XK00000000, B1X800000000 | false |

## Source Trace

- Source slide: Slide 2, Slide 3, Slide 4, Slide 5
- Original extracted text: `source-ppts/extracted-text/zip-1_1_GGN_家用小电器_咖啡机_故障树_V1.1.md`
- Original generated skill: `machine-troubleshooting-skills/batch-03/coffee-machine-skill-pack-v1/skills/coffee-machine-coffee-bean-detection.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
