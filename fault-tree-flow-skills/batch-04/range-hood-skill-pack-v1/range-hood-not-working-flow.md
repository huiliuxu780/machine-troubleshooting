---
name: range-hood-not-working-flow
device_type: 烟机
issue_type: 不工作
source_batch: batch-04
source_file: zip-1/1/GGN_烟机产品故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "烟机"
  - "不工作"
  - "不启动"
  - "通电不工作"
---

# 烟机 - 不工作

## Trigger Keywords

- 烟机
- 不工作
- 不启动
- 通电不工作

## Flow

```mermaid
flowchart TD
  start["不工作"]
  n001{"有机器上有什么显示？"}
  n002{"通电不工作"}
  n003{"是风机是一直不工作还是有时工作有时不不工作呢？"}
  n004{"显示正常，电机不工作，照明灯正常"}
  n005{"照明灯正常，无显示，电机不工作"}
  n006["将厨房的空气开关断开"]
  n007["分钟再重新通电观察。如还有问题，安排工程师上门检查"]
  n008["安排工程师上门检查"]
  n009{"滤网有积油"}
  n010{"看一下滤油网上是否有积油？"}
  n011["安排技术人员上门检查"]
  n012["滤网油污太多，会导致烟机吸力减弱，建议将滤网（导烟板）拆下清洗后再使用观察"]
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 -->|通电不工作| n003
  n003 --> n004
  n004 -->|显示正常，电机不工作，照明灯正常| n005
  n005 -->|照明灯正常，无显示，电机不工作| n006
  n006 --> n007
  n007 --> n008
  n008 --> n009
  n009 -->|滤网有积油| n010
  n010 --> n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 11A200000000, 131500000000, 140000000000, AW442120CN, B180E5000000, B30300000000 | true |

## Source Trace

- Source slide: Slide 5, Slide 2, Slide 3, Slide 4
- Original extracted text: `source-ppts/extracted-text/zip-1_1_GGN_烟机产品故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-04/range-hood-skill-pack-v1/skills/range-hood-not-working.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
