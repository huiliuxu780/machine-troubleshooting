---
name: range-hood-07-v1-0-not-working-flow
device_type: 吸油烟机
issue_type: 不工作
source_batch: batch-04
source_file: zip-new-folder/新建文件夹/07-吸油烟机故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "吸油烟机"
  - "不工作"
  - "不启动"
  - "通电不工作"
---

# 吸油烟机 - 不工作

## Trigger Keywords

- 吸油烟机
- 不工作
- 不启动
- 通电不工作

## Flow

```mermaid
flowchart TD
  start["不工作"]
  n001{"有机器上有什么显示？"}
  n002{"通电不工作"}
  n003["转至“显示异常”"]
  n004{"是风机是一直不工作还是有时工作有时不不工作呢？"}
  n005{"显示正常，电机不工作，照明灯正常"}
  n006{"照明灯正常，无显示，电机不工作"}
  n007["将厨房的空气开关断开"]
  n008["分钟再重新通电观察。如还有问题，安排工程师上门检查"]
  n009["安排工程师上门检查"]
  n010{"分钟后是否工作"}
  n011{"调整变频模块的连接"}
  n012{"滤网有积油"}
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 -->|通电不工作| n003
  n003 --> n004
  n004 --> n005
  n005 -->|显示正常，电机不工作，照明灯正常| n006
  n006 -->|照明灯正常，无显示，电机不工作| n007
  n007 --> n008
  n008 --> n009
  n009 --> n010
  n010 --> n011
  n011 -->|调整变频模块的连接| n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 11A200000000, 131500000000, 30300000000, B180E5000000, B30300000000 | true |

## Source Trace

- Source slide: Slide 5, Slide 6, Slide 1, Slide 2
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_07-吸油烟机故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-04/range-hood-07-v1-0-skill-pack-v1/skills/range-hood-07-v1-0-not-working.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
