---
name: steam-oven-display-error-flow
device_type: 蒸箱
issue_type: 显示异常
source_batch: batch-08
source_file: zip-new-folder/新建文件夹/抽屉蒸箱_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "蒸箱"
  - "显示异常"
  - "故障代码"
  - "E代码"
  - "E 代码"
  - "异常显示"
  - "显示"
---

# 蒸箱 - 显示异常

## Trigger Keywords

- 蒸箱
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
  n001{"机器内部有加热声音和蒸汽吗？"}
  n002["机器正在工作，当内部温度达到设定温度后，设置的工作时间才会倒计时。建议再观察使用"]
  n003{"通电但不启动"}
  n004["跳转到“显示"]
  n005{"抽屉是否推到位？"}
  n006{"冰箱上显示什么"}
  n007{"开头的代码"}
  n008{"代码含义"}
  n009["派工"]
  n010{"重新联网配对观察机器是否可以升级成功"}
  n011{"E0017"}
  n012{"不通电"}
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 --> n003
  n003 -->|通电但不启动| n004
  n004 --> n005
  n005 --> n006
  n006 --> n007
  n007 -->|开头的代码| n008
  n008 -->|代码含义| n009
  n009 --> n010
  n010 --> n011
  n011 -->|E0017| n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 11A200000000, 130000000000, 17E000000000, 17E000000BM9, 17E000000E16, 17E000000E17, 17E000000X05, 17E000000X06, 17E000000X09, 17E000000X11, 17E000000ZJ3, 17E000000ZU7 | true |

## Source Trace

- Source slide: Slide 3, Slide 5, Slide 2, Slide 4
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_抽屉蒸箱_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-08/steam-oven-skill-pack-v1/skills/steam-oven-display-error.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
