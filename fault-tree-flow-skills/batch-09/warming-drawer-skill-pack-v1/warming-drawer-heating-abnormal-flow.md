---
name: warming-drawer-heating-abnormal-flow
device_type: 暖碟抽屉
issue_type: 加热异常
source_batch: batch-09
source_file: zip-new-folder/新建文件夹/暖碟抽屉V_1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "暖碟抽屉"
  - "加热异常"
  - "不加热"
  - "加热慢"
  - "加热过度"
  - "加热不均"
---

# 暖碟抽屉 - 加热异常

## Trigger Keywords

- 暖碟抽屉
- 加热异常
- 不加热
- 加热慢
- 加热过度
- 加热不均

## Flow

```mermaid
flowchart TD
  start["加热异常"]
  n001{"的任意档位，上面的电源指示灯亮吗？"}
  n002{"有旋钮开关"}
  n003{"用家中其它小电器测试插座是否通电？"}
  n004["建议找专业的电工上门检查家中电路"]
  n005{"拉开抽屉，看右侧是否有旋钮开关"}
  n006{"？"}
  n007{"插座有电"}
  n008{""}
  n009["安排工程师上门"]
  n010{"检查一下电源插座有没有电？"}
  n011{"电源灯不亮"}
  n012{"电源灯亮"}
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 -->|有旋钮开关| n003
  n003 --> n004
  n004 --> n005
  n005 --> n006
  n006 --> n007
  n007 -->|插座有电| n008
  n008 -->|| n009
  n009 --> n010
  n010 --> n011
  n011 -->|电源灯不亮| n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, A11000000000 | false |

## Source Trace

- Source slide: Slide 1, Slide 2, Slide 3, Slide 4
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_暖碟抽屉V_1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-09/warming-drawer-skill-pack-v1/skills/warming-drawer-heating-abnormal.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
