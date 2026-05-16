---
name: range-hood-door-problem-flow
device_type: 烟机
issue_type: 门问题
source_batch: batch-04
source_file: zip-1/1/GGN_烟机产品故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "烟机"
  - "门问题"
  - "门打不开"
  - "门关不上"
  - "门关不严"
  - "门体"
  - "门"
---

# 烟机 - 门问题

## Trigger Keywords

- 烟机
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
  n001{"滤网有积油"}
  n002{"看一下滤油网上是否有积油？"}
  n003["安排技术人员上门检查"]
  n004["滤网油污太多，会导致烟机吸力减弱，建议将滤网（导烟板）拆下清洗后再使用观察"]
  n005{"吸力问题"}
  n006["提醒：如果是多层复合滤网，建议使用洗碗机高温程序清洗，如果没有洗碗机需使用清洁剂配合高温热水浸泡后彻底清洗"]
  n007{"清理无效"}
  n008["不规则运转声音"]
  n009{"是类似“呼呼”的风声吗？"}
  n010{"机器是新买的还是使用了一段时间？"}
  n011{"提醒"}
  n012{"个月以内算新机"}
  r001["结果：dispatch"]
  start --> n001
  n001 -->|滤网有积油| n002
  n002 --> n003
  n003 --> n004
  n004 --> n005
  n005 -->|吸力问题| n006
  n006 --> n007
  n007 -->|清理无效| n008
  n008 --> n009
  n009 --> n010
  n010 --> n011
  n011 -->|提醒| n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 11A200000000, 131500000000, 140000000000, AW442120CN, B180E5000000, B30300000000 | true |

## Source Trace

- Source slide: Slide 2, Slide 3, Slide 4, Slide 5
- Original extracted text: `source-ppts/extracted-text/zip-1_1_GGN_烟机产品故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-04/range-hood-skill-pack-v1/skills/range-hood-door-problem.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
