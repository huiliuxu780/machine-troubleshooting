---
name: planter-seed-capsule-flow
device_type: 种植机
issue_type: 种子胶囊问题
source_batch: batch-09
source_file: zip-new-folder/新建文件夹/种植机V_1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "种植机"
  - "种子胶囊问题"
  - "胶囊贴纸"
  - "收到的种子不符"
  - "发错类型"
---

# 种植机 - 种子胶囊问题

## Trigger Keywords

- 种植机
- 种子胶囊问题
- 胶囊贴纸
- 收到的种子不符
- 发错类型

## Flow

```mermaid
flowchart TD
  start["种子胶囊问题"]
  n001{"发错类型"}
  n002["抱歉给带来不便。建议直接联系店铺客服（微信商城）进行退换或补发"]
  n003{"这可能"}
  n004["是由于运输期间的摇晃造成的胶囊表层破损。但不会影响商品本身的使用，放心"]
  n005{"当前遇到了什么问题"}
  n006{"？"}
  n007{"种植前"}
  n008["不派工，不准备配件"]
  r001["结果：dispatch"]
  start --> n001
  n001 -->|发错类型| n002
  n002 --> n003
  n003 -->|这可能| n004
  n004 --> n005
  n005 --> n006
  n006 --> n007
  n007 -->|种植前| n008
  n008 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 160100000000, 17X000000000 | false |

## Source Trace

- Source slide: Slide 3, Slide 2
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_种植机V_1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-09/planter-skill-pack-v1/skills/planter-seed-capsule.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
