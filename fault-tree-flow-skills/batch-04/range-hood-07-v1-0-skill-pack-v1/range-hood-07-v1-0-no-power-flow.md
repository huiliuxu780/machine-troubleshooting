---
name: range-hood-07-v1-0-no-power-flow
device_type: 吸油烟机
issue_type: 不通电
source_batch: batch-04
source_file: zip-new-folder/新建文件夹/07-吸油烟机故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "吸油烟机"
  - "不通电"
  - "没电"
  - "不显示"
---

# 吸油烟机 - 不通电

## Trigger Keywords

- 吸油烟机
- 不通电
- 没电
- 不显示

## Flow

```mermaid
flowchart TD
  start["不通电"]
  n001{"厨房其他插座有电"}
  n002{"检查一下厨房里其他插座是否有电？"}
  n003["安排技术人员上门检查"]
  n004["建议专业的电工或者物业检查家中的电源。（可以联系物业或电工"]
  n005{"分钟后是否工作"}
  n006{"检查电源插头受否松动"}
  n007{"有机器上有什么显示？"}
  n008{"通电不工作"}
  n009["转至“显示异常”"]
  n010{"是风机是一直不工作还是有时工作有时不不工作呢？"}
  n011{"显示正常，电机不工作，照明灯正常"}
  n012{"照明灯正常，无显示，电机不工作"}
  r001["结果：dispatch"]
  start --> n001
  n001 -->|厨房其他插座有电| n002
  n002 --> n003
  n003 --> n004
  n004 --> n005
  n005 --> n006
  n006 -->|检查电源插头受否松动| n007
  n007 --> n008
  n008 -->|通电不工作| n009
  n009 --> n010
  n010 --> n011
  n011 -->|显示正常，电机不工作，照明灯正常| n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 11A200000000, 131500000000, B180E5000000 | true |

## Source Trace

- Source slide: Slide 4, Slide 1, Slide 5, Slide 6
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_07-吸油烟机故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-04/range-hood-07-v1-0-skill-pack-v1/skills/range-hood-07-v1-0-no-power.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
