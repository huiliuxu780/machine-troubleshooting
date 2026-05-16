---
name: refrigeration-product-no-cooling-flow
device_type: 制冷产品
issue_type: 不制冷
source_batch: batch-03
source_file: zip-1/1/GGN_制冷产品故障树_V1.1.pptx
needs_source_confirmation: true
entry_keywords:
  - "制冷产品"
  - "不制冷"
  - "制冷差"
  - "冷藏"
  - "冷冻"
  - "保鲜"
---

# 制冷产品 - 不制冷

## Trigger Keywords

- 制冷产品
- 不制冷
- 制冷差
- 冷藏
- 冷冻
- 保鲜

## Flow

```mermaid
flowchart TD
  start["不制冷"]
  n001{"冰箱是一直保持通电的状态吗？比如说有没有停过电、门有没有关好之类"}
  n002{"是所有间室"}
  n003{"冷藏室"}
  n004{"保鲜室不制冷？"}
  n005{"什么食物融化？有没有雪糕？"}
  n006{"电磁阀、变频模块"}
  n007{"断电"}
  n008["分钟后重启，派工"]
  n009["建议将冰箱门关好，也可以把速冻功能打开，观察"]
  n010{"小时，看一下冰箱温度能不能降下来"}
  n011{"接受"}
  n012{"ACC"}
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 --> n003
  n003 -->|冷藏室| n004
  n004 --> n005
  n005 --> n006
  n006 -->|电磁阀、变频模块| n007
  n007 -->|断电| n008
  n008 --> n009
  n009 --> n010
  n010 --> n011
  n011 -->|接受| n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 126000000000, 1260001XZ000, 126100000000, 126200000000, 160100X51000, 160100X84000, 160100X89000, 160100X95000, 17O700000000, A12200000000, A50100000000, B21100000000, B42000000000, B428001ZI000 | true |

## Source Trace

- Source slide: Slide 3, Slide 9, Slide 18, Slide 13
- Original extracted text: `source-ppts/extracted-text/zip-1_1_GGN_制冷产品故障树_V1.1.md`
- Original generated skill: `machine-troubleshooting-skills/batch-03/refrigeration-product-skill-pack-v1/skills/refrigeration-product-no-cooling.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
