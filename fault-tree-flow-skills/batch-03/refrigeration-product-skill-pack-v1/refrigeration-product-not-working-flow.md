---
name: refrigeration-product-not-working-flow
device_type: 制冷产品
issue_type: 不工作
source_batch: batch-03
source_file: zip-1/1/GGN_制冷产品故障树_V1.1.pptx
needs_source_confirmation: true
entry_keywords:
  - "制冷产品"
  - "不工作"
  - "不启动"
  - "通电不工作"
---

# 制冷产品 - 不工作

## Trigger Keywords

- 制冷产品
- 不工作
- 不启动
- 通电不工作

## Flow

```mermaid
flowchart TD
  start["不工作"]
  n001{"是哪个位置的灯不亮（发暗"}
  n002{"零度室"}
  n003{"冰箱的显示屏亮吗？"}
  n004{"所有灯都不亮"}
  n005{"不亮"}
  n006["安排工程师上门检查"]
  n007{"需要配件"}
  n008["跳转"]
  n009{"是冷藏室哪个位置的灯不亮"}
  n010{"闪烁？"}
  n011{"顶灯"}
  n012{"操作面板上，是否打开了"}
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 -->|零度室| n003
  n003 --> n004
  n004 -->|所有灯都不亮| n005
  n005 -->|不亮| n006
  n006 --> n007
  n007 -->|需要配件| n008
  n008 --> n009
  n009 --> n010
  n010 --> n011
  n011 -->|顶灯| n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 11A200000000, 160100X51000, 160100X84000, 160100X89000, 160100X95000, 17O700000000 | true |

## Source Trace

- Source slide: Slide 13, Slide 2
- Original extracted text: `source-ppts/extracted-text/zip-1_1_GGN_制冷产品故障树_V1.1.md`
- Original generated skill: `machine-troubleshooting-skills/batch-03/refrigeration-product-skill-pack-v1/skills/refrigeration-product-not-working.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
