---
name: disinfection-cabinet-not-working-flow
device_type: 消毒柜
issue_type: 不工作
source_batch: batch-09
source_file: zip-new-folder/新建文件夹/消毒柜故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "消毒柜"
  - "不工作"
  - "不启动"
  - "通电不工作"
---

# 消毒柜 - 不工作

## Trigger Keywords

- 消毒柜
- 不工作
- 不启动
- 通电不工作

## Flow

```mermaid
flowchart TD
  start["不工作"]
  n001{"没有关到位"}
  n002["建议重新摆正餐具后关上"]
  n003{"重新关门机器仍不能工作"}
  n004["可能是门没有关好造成的，建议继续观察使用"]
  n005["转"]
  n006{"厨房其他电器是否通电？"}
  n007{"厨房其他插座有电"}
  n008{""}
  n009["安排工程师上门"]
  n010{"检查"}
  n011["联系物业或电工进行电路检查"]
  n012{"是一直没有紫色光，还是工作一段时间后紫色灯熄灭了？"}
  r001["结果：dispatch"]
  start --> n001
  n001 -->|没有关到位| n002
  n002 --> n003
  n003 -->|重新关门机器仍不能工作| n004
  n004 --> n005
  n005 --> n006
  n006 --> n007
  n007 -->|厨房其他插座有电| n008
  n008 -->|| n009
  n009 --> n010
  n010 -->|检查| n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 160100X36000, 17O7D5000000 | false |

## Source Trace

- Source slide: Slide 4, Slide 2, Slide 3, Slide 6
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_消毒柜故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-09/disinfection-cabinet-skill-pack-v1/skills/disinfection-cabinet-not-working.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
