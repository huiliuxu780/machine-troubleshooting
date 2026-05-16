---
name: microwave-oven-not-working-flow
device_type: 微波炉
issue_type: 不工作
source_batch: batch-05
source_file: zip-new-folder/新建文件夹/15-微波炉故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "微波炉"
  - "不工作"
  - "不启动"
  - "通电不工作"
---

# 微波炉 - 不工作

## Trigger Keywords

- 微波炉
- 不工作
- 不启动
- 通电不工作

## Flow

```mermaid
flowchart TD
  start["不工作"]
  n001{"不方便确认插座是否有电"}
  n002["安排技术人员上门检查"]
  n003["联系物业或电工进行电路检查"]
  n004{"用别的小电器插在微波炉的插座上，看是否有电"}
  n005{"声音问题"}
  n006["圆盘转不动"]
  n007{"未解决"}
  n008["可能是门未关好或是未按开始键，重新关门后，按下开始键再试试。（若是触摸屏，建议用拇指指腹按压"]
  n009{"不通电"}
  n010{"微波炉故障"}
  n011{"通电不工作"}
  n012["圆盘不转动"]
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 --> n003
  n003 --> n004
  n004 --> n005
  n005 -->|声音问题| n006
  n006 --> n007
  n007 -->|未解决| n008
  n008 --> n009
  n009 -->|不通电| n010
  n010 -->|微波炉故障| n011
  n011 -->|通电不工作| n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 11A200000000 | false |

## Source Trace

- Source slide: Slide 2, Slide 3, Slide 4, Slide 1
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_15-微波炉故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-05/microwave-oven-skill-pack-v1/skills/microwave-oven-not-working.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
