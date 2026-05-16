---
name: egg-beater-whipping-abnormal-flow
device_type: 打蛋器
issue_type: 工作但不能正常打发
source_batch: batch-08
source_file: zip-new-folder/新建文件夹/打蛋器（已完成）V _1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "打蛋器"
  - "工作但不能正常打发"
  - "不能正常打发"
  - "搅拌"
---

# 打蛋器 - 工作但不能正常打发

## Trigger Keywords

- 打蛋器
- 工作但不能正常打发
- 不能正常打发
- 搅拌

## Flow

```mermaid
flowchart TD
  start["工作但不能正常打发"]
  n001{"是某"}
  n002{"一个档位不"}
  n003["工作、打发桨不转、打发桨转速低、时而工作时而不工作"]
  n004["登记服务"]
  n005["寄修方案：寄整机"]
  n006{"不工作"}
  n007["不运转"]
  n008{"是否有外力挤压过？（排查是否是人为原因引起的"}
  n009["寄修方案"]
  n010{"是电机工作时的嗡嗡声还是其它的声音？"}
  n011{"揉面钩变形"}
  n012["了。如果需要更换配件我来为登记服务"]
  r001["结果：unknown"]
  start --> n001
  n001 --> n002
  n002 -->|一个档位不| n003
  n003 --> n004
  n004 --> n005
  n005 --> n006
  n006 -->|不工作| n007
  n007 --> n008
  n008 --> n009
  n009 --> n010
  n010 --> n011
  n011 -->|揉面钩变形| n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | unknown | 111100000000, 1400H1000000, 160100000000 | false |

## Source Trace

- Source slide: Slide 4, Slide 5, Slide 7, Slide 2
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_打蛋器_已完成_V__1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-08/egg-beater-skill-pack-v1/skills/egg-beater-whipping-abnormal.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
