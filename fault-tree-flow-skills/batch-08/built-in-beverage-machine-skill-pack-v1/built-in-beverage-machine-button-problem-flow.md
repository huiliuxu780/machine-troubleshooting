---
name: built-in-beverage-machine-button-problem-flow
device_type: 嵌饮机
issue_type: 按键问题
source_batch: batch-08
source_file: zip-new-folder/新建文件夹/嵌饮机故障树 V_1.00.pptx
needs_source_confirmation: true
entry_keywords:
  - "嵌饮机"
  - "按键问题"
  - "按键"
  - "触摸"
  - "面板"
---

# 嵌饮机 - 按键问题

## Trigger Keywords

- 嵌饮机
- 按键问题
- 按键
- 触摸
- 面板

## Flow

```mermaid
flowchart TD
  start["按键问题"]
  n001{"显示屏上冰水图标"}
  n002{"或按键"}
  n003{"亮不亮？"}
  n004{"不亮"}
  n005["长按“冰水”键"]
  n006{"秒，重新激活冰水功能"}
  n007["秒，激活冰水功能，再观察使用"]
  n008{"闪烁"}
  n009["派工"]
  n010{"是哪个出水模式下出现的异味"}
  n011{"常温模式"}
  n012{"所有模式"}
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 -->|或按键| n003
  n003 --> n004
  n004 -->|不亮| n005
  n005 --> n006
  n006 -->|秒，重新激活冰水功能| n007
  n007 --> n008
  n008 -->|闪烁| n009
  n009 --> n010
  n010 --> n011
  n011 -->|常温模式| n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 126000000000, 160100XE8000, 17E000000E04, 17E000000E07, 17E000000E12, 17E000000E13, 17E000000E16, 17E000000E18, 17E000000E21, 190000000000, E000000E01, E000000E02, E000000E03, E000000E05, E000000E06, E000000E08, E000000E09, E000000E11, E000000E14, E000000E15, E000000E17, E000000E19 | false |

## Source Trace

- Source slide: Slide 2, Slide 8, Slide 12, Slide 14
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_嵌饮机故障树_V_1.00.md`
- Original generated skill: `machine-troubleshooting-skills/batch-08/built-in-beverage-machine-skill-pack-v1/skills/built-in-beverage-machine-button-problem.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
