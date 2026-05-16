---
name: range-hood-07-v1-0-cleaning-descaling-flow
device_type: 吸油烟机
issue_type: 清洁/除垢
source_batch: batch-04
source_file: zip-new-folder/新建文件夹/07-吸油烟机故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "吸油烟机"
  - "清洁/除垢"
  - "清洁"
  - "除垢"
  - "钙化"
  - "油污"
---

# 吸油烟机 - 清洁/除垢

## Trigger Keywords

- 吸油烟机
- 清洁/除垢
- 清洁
- 除垢
- 钙化
- 油污

## Flow

```mermaid
flowchart TD
  start["清洁/除垢"]
  n001{"滤网有积油"}
  n002{"看一下滤油网上是否有积油？"}
  n003["安排技术人员上门检查"]
  n004["滤网油污太多，会导致烟机吸力减弱，建议将滤网（导烟板）拆下清洗后再使用观察"]
  n005{"清理无效"}
  n006["不规则运转声音"]
  n007{"是类似“呼呼”的风声吗？"}
  n008{"机器是新买的还是使用了一段时间？"}
  n009{"提醒"}
  n010{"个月以内算新机"}
  n011["档位越高，风机转速越高，风量越大，两者叠加起来，声音就更大"]
  n012["滤网油污太多，会导致声音变大，建议将滤网（导烟板）拆下清洗后再使用观察。如声音还是比较大，建议对机器进行拆机清洗，到时可以联系"]
  r001["结果：dispatch"]
  start --> n001
  n001 -->|滤网有积油| n002
  n002 --> n003
  n003 --> n004
  n004 --> n005
  n005 -->|清理无效| n006
  n006 --> n007
  n007 --> n008
  n008 --> n009
  n009 -->|提醒| n010
  n010 -->|个月以内算新机| n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 140000000000, 17O000000000, 17O700000000, 30300000000, B30300000000, B5X100000000, DWE99BN80W, LC87FA951W, LC88EN951W, LC88FN950W, LC88FN95SW, LC89EN955W | true |

## Source Trace

- Source slide: Slide 2, Slide 3, Slide 8, Slide 9
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_07-吸油烟机故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-04/range-hood-07-v1-0-skill-pack-v1/skills/range-hood-07-v1-0-cleaning-descaling.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
