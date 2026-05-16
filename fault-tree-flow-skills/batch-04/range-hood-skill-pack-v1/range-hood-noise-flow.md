---
name: range-hood-noise-flow
device_type: 烟机
issue_type: 声音问题
source_batch: batch-04
source_file: zip-1/1/GGN_烟机产品故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "烟机"
  - "声音问题"
  - "声音"
  - "噪音"
  - "异响"
  - "振动"
---

# 烟机 - 声音问题

## Trigger Keywords

- 烟机
- 声音问题
- 声音
- 噪音
- 异响
- 振动

## Flow

```mermaid
flowchart TD
  start["声音问题"]
  n001{"清理无效"}
  n002["不规则运转声音"]
  n003{"是类似“呼呼”的风声吗？"}
  n004["安排技术人员上门检查"]
  n005{"机器是新买的还是使用了一段时间？"}
  n006{"提醒"}
  n007{"个月以内算新机"}
  n008["档位越高，风机转速越高，风量越大，两者叠加起来，声音就更大。另外，做饭高峰期时公共烟道背压更大，尤其是低楼层，就会导致排风声音…"]
  n009["滤网油污太多，会导致声音变大，建议将滤网（导烟板）拆下清洗后再使用观察。如声音还是比较大，建议对机器进行拆机清洗，到时可以联系"]
  n010{"风哨声"}
  n011["由于烟机在运行时会从室内抽走空气并通过烟道排出到室外，这时候室内就需要补充空气，由于门窗紧闭，空气补充困难，会在门窗的缝隙处形…"]
  n012{"滤网有积油"}
  r001["结果：dispatch"]
  start --> n001
  n001 -->|清理无效| n002
  n002 --> n003
  n003 --> n004
  n004 --> n005
  n005 --> n006
  n006 -->|提醒| n007
  n007 -->|个月以内算新机| n008
  n008 --> n009
  n009 --> n010
  n010 -->|风哨声| n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 11A200000000, 131500000000, 140000000000, AW442120CN, B180E5000000, B30300000000 | true |

## Source Trace

- Source slide: Slide 3, Slide 2, Slide 4, Slide 5
- Original extracted text: `source-ppts/extracted-text/zip-1_1_GGN_烟机产品故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-04/range-hood-skill-pack-v1/skills/range-hood-noise.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
