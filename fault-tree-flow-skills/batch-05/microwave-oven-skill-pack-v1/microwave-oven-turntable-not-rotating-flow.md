---
name: microwave-oven-turntable-not-rotating-flow
device_type: 微波炉
issue_type: 圆盘不转
source_batch: batch-05
source_file: zip-new-folder/新建文件夹/15-微波炉故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "微波炉"
  - "圆盘不转"
  - "圆盘转不动"
---

# 微波炉 - 圆盘不转

## Trigger Keywords

- 微波炉
- 圆盘不转
- 圆盘转不动

## Flow

```mermaid
flowchart TD
  start["圆盘不转"]
  n001{"声音问题"}
  n002["圆盘不转动"]
  n003{"不方便确认插座是否有电"}
  n004{"不通电"}
  n005{"微波炉故障"}
  n006["安排技术人员上门检查"]
  n007{"通电不工作"}
  n008["联系物业或电工进行电路检查"]
  n009{"用别的小电器插在微波炉的插座上，看是否有电"}
  n010{"加热异常"}
  n011["之前只是关闭了时钟显示，建议观察使用，有需要再联系"]
  n012{"按一下机器上的时钟按键，看是否有显示？"}
  r001["结果：dispatch"]
  start --> n001
  n001 -->|声音问题| n002
  n002 --> n003
  n003 --> n004
  n004 -->|不通电| n005
  n005 -->|微波炉故障| n006
  n006 --> n007
  n007 -->|通电不工作| n008
  n008 --> n009
  n009 --> n010
  n010 -->|加热异常| n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 11100000000, 111100000000, 11A200000000, 131500000320 | false |

## Source Trace

- Source slide: Slide 1, Slide 4, Slide 5, Slide 6
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_15-微波炉故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-05/microwave-oven-skill-pack-v1/skills/microwave-oven-turntable-not-rotating.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
