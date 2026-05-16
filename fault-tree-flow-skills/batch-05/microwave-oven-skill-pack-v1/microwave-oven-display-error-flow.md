---
name: microwave-oven-display-error-flow
device_type: 微波炉
issue_type: 显示异常
source_batch: batch-05
source_file: zip-new-folder/新建文件夹/15-微波炉故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "微波炉"
  - "显示异常"
  - "故障代码"
  - "E代码"
  - "E 代码"
  - "异常显示"
  - "显示"
---

# 微波炉 - 显示异常

## Trigger Keywords

- 微波炉
- 显示异常
- 故障代码
- E代码
- E 代码
- 异常显示
- 显示

## Flow

```mermaid
flowchart TD
  start["显示异常"]
  n001{"显示屏上有什么显示？"}
  n002{"提醒设置北京时间"}
  n003{"声音问题"}
  n004["圆盘转不动"]
  n005{"显示异常"}
  n006{"按一下机器上的时钟按键，看是否有显示？"}
  n007{"黑屏"}
  n008["之前只是关闭了时钟显示，建议观察使用，有需要再联系"]
  n009{"机器门打开后，照明灯亮不亮？"}
  n010["跳转至“不通电”"]
  n011["安排技术人员上门检查"]
  n012{"不亮"}
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 -->|提醒设置北京时间| n003
  n003 -->|声音问题| n004
  n004 --> n005
  n005 -->|显示异常| n006
  n006 --> n007
  n007 -->|黑屏| n008
  n008 --> n009
  n009 --> n010
  n010 --> n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 11A200000000, 130000000000, 13X600000000 | false |

## Source Trace

- Source slide: Slide 16, Slide 1, Slide 2, Slide 3
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_15-微波炉故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-05/microwave-oven-skill-pack-v1/skills/microwave-oven-display-error.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
