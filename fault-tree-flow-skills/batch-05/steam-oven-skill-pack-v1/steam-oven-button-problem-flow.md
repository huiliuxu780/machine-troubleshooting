---
name: steam-oven-button-problem-flow
device_type: 蒸箱
issue_type: 按键问题
source_batch: batch-05
source_file: zip-new-folder/新建文件夹/09-蒸箱故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "蒸箱"
  - "按键问题"
  - "按键"
  - "触摸"
  - "面板"
---

# 蒸箱 - 按键问题

## Trigger Keywords

- 蒸箱
- 按键问题
- 按键
- 触摸
- 面板

## Flow

```mermaid
flowchart TD
  start["按键问题"]
  n001{""}
  n002{"显示屏或机器操作面板上显示什么内容？"}
  n003["可能是长时间按住按键或按键被卡住，建议断电后重新通电"]
  n004["机器需要设置北京时间后才能工作。建议设置后再观察"]
  n005{"提醒除垢或除垢未完"}
  n006["成，机器无法工作。建议"]
  n007{"水快、蒸制时进水不止"}
  n008["跳转到“显示"]
  n009{"部分型号，关机时童锁不亮，可以按下电源键确认是否开启了童锁"}
  n010{"蒸箱解除童锁"}
  n011["安排技术员上门检查"]
  n012{"按键无反应"}
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 --> n003
  n003 --> n004
  n004 --> n005
  n005 -->|提醒除垢或除垢未完| n006
  n006 --> n007
  n007 -->|水快、蒸制时进水不止| n008
  n008 --> n009
  n009 --> n010
  n010 -->|蒸箱解除童锁| n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 11A200000000, 130000000000, 17E000000000, 17E00000000C, 17E0000000F8, 17E000000E11, 17E000000Y06, 17E000000Y29, 17E000000Y39 | true |

## Source Trace

- Source slide: Slide 4, Slide 12, Slide 2, Slide 3
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_09-蒸箱故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-05/steam-oven-skill-pack-v1/skills/steam-oven-button-problem.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
