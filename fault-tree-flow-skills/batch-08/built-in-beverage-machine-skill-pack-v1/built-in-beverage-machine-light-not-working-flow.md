---
name: built-in-beverage-machine-light-not-working-flow
device_type: 嵌饮机
issue_type: 照明灯不亮
source_batch: batch-08
source_file: zip-new-folder/新建文件夹/嵌饮机故障树 V_1.00.pptx
needs_source_confirmation: true
entry_keywords:
  - "嵌饮机"
  - "照明灯不亮"
  - "照明灯"
  - "灯不亮"
  - "灯"
---

# 嵌饮机 - 照明灯不亮

## Trigger Keywords

- 嵌饮机
- 照明灯不亮
- 照明灯
- 灯不亮
- 灯

## Flow

```mermaid
flowchart TD
  start["照明灯不亮"]
  n001{"现在灯是什么颜色的？"}
  n002{"白色"}
  n003{"显示屏上有其他显示嘛？"}
  n004{"红色"}
  n005["跳转至“"]
  n006["打开前舱门，关闭电源开关后重启，如仍显示错误代码，为安排工程师上门"]
  r001["结果：unknown"]
  start --> n001
  n001 --> n002
  n002 -->|白色| n003
  n003 --> n004
  n004 -->|红色| n005
  n005 --> n006
  n006 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | unknown | 13X600000000, 17E000000E04, 17E000000E07, 17E000000E12, 17E000000E13, 17E000000E16, 17E000000E18, 17E000000E21, E000000E01, E000000E02, E000000E03, E000000E05, E000000E06, E000000E08, E000000E09, E000000E11, E000000E14, E000000E15, E000000E17, E000000E19 | false |

## Source Trace

- Source slide: Slide 2, Slide 9, Slide 14, Slide 15
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_嵌饮机故障树_V_1.00.md`
- Original generated skill: `machine-troubleshooting-skills/batch-08/built-in-beverage-machine-skill-pack-v1/skills/built-in-beverage-machine-light-not-working.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
