---
name: built-in-beverage-machine-display-error-flow
device_type: 嵌饮机
issue_type: 显示异常
source_batch: batch-08
source_file: zip-new-folder/新建文件夹/嵌饮机故障树 V_1.00.pptx
needs_source_confirmation: true
entry_keywords:
  - "嵌饮机"
  - "显示异常"
  - "故障代码"
  - "E代码"
  - "E 代码"
  - "异常显示"
  - "显示"
---

# 嵌饮机 - 显示异常

## Trigger Keywords

- 嵌饮机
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
  n001{"显示屏是否有异常图标"}
  n002{"闪烁或"}
  n003{"错误代码？"}
  n004{"无异常显示"}
  n005{"确认下水阀"}
  n006{"是否打开"}
  n007{"或者家中是否停水？"}
  n008{"显示故障代码或图标"}
  n009{"是哪个程序不出水？"}
  n010{"水阀未开"}
  n011{"水阀已开，未停水"}
  n012["跳转至“"]
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 -->|闪烁或| n003
  n003 --> n004
  n004 -->|无异常显示| n005
  n005 --> n006
  n006 --> n007
  n007 --> n008
  n008 -->|显示故障代码或图标| n009
  n009 --> n010
  n010 -->|水阀未开| n011
  n011 -->|水阀已开，未停水| n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 138400000000, 13X600000000, 16B400XQ3000, A18000000000 | false |

## Source Trace

- Source slide: Slide 7, Slide 9, Slide 11, Slide 2
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_嵌饮机故障树_V_1.00.md`
- Original generated skill: `machine-troubleshooting-skills/batch-08/built-in-beverage-machine-skill-pack-v1/skills/built-in-beverage-machine-display-error.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
