---
name: refrigeration-product-door-problem-flow
device_type: 制冷产品
issue_type: 门问题
source_batch: batch-03
source_file: zip-1/1/GGN_制冷产品故障树_V1.1.pptx
needs_source_confirmation: true
entry_keywords:
  - "制冷产品"
  - "门问题"
  - "门打不开"
  - "门关不上"
  - "门关不严"
  - "门体"
  - "门"
---

# 制冷产品 - 门问题

## Trigger Keywords

- 制冷产品
- 门问题
- 门打不开
- 门关不上
- 门关不严
- 门体
- 门

## Flow

```mermaid
flowchart TD
  start["门问题"]
  n001{"是哪扇门关不严？"}
  n002{"是无吸力"}
  n003{"吸力不足还是门无法关到位或翻板无法自动开合？"}
  n004{"吸力不足还是门无法关到位？"}
  n005{"冷藏室"}
  n006{"检查封条是否有变形"}
  n007["开裂的情况，如果没有，也可以清洁按压封条后再观察"]
  n008["派工"]
  n009{"检查一下会不会由于食物太多，导致抽屉无法完全推到位？"}
  n010{"抽屉已推到位"}
  n011{"不接受"}
  n012{"的产品，检查冷藏室排水孔是否通畅，尝试疏通排水孔，见排水孔堵塞"}
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 --> n003
  n003 --> n004
  n004 --> n005
  n005 -->|冷藏室| n006
  n006 --> n007
  n007 --> n008
  n008 --> n009
  n009 --> n010
  n010 -->|抽屉已推到位| n011
  n011 -->|不接受| n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 11A200000000, 126000000000, 1260001XZ000, 126100000000, 126200000000, 160100XA1000, 160100XA2000, 160100XA3000, 690200000000, 69020011B000, 69020011C000, 690200X35000, 694200000000, B21100000000 | true |

## Source Trace

- Source slide: Slide 14, Slide 15, Slide 2, Slide 3
- Original extracted text: `source-ppts/extracted-text/zip-1_1_GGN_制冷产品故障树_V1.1.md`
- Original generated skill: `machine-troubleshooting-skills/batch-03/refrigeration-product-skill-pack-v1/skills/refrigeration-product-door-problem.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
