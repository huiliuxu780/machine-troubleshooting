---
name: disinfection-cabinet-light-not-working-flow
device_type: 消毒柜
issue_type: 照明灯不亮
source_batch: batch-09
source_file: zip-new-folder/新建文件夹/消毒柜故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "消毒柜"
  - "照明灯不亮"
  - "照明灯"
  - "灯不亮"
  - "灯"
---

# 消毒柜 - 照明灯不亮

## Trigger Keywords

- 消毒柜
- 照明灯不亮
- 照明灯
- 灯不亮
- 灯

## Flow

```mermaid
flowchart TD
  start["照明灯不亮"]
  n001{"显示屏亮"}
  n002["机器是正常的，建议"]
  n003["观察使用"]
  n004{"任意按一个按键，看显示屏是否会亮？"}
  n005{"开门后照明灯仍不亮"}
  n006["安排工程师上门检查"]
  n007["转“"]
  n008{"显示屏有什么显示？"}
  n009{"照明灯亮"}
  n010{"拉开机器的门，照明灯亮不亮？"}
  n011{"机器是是否已经开始工作了吗？"}
  n012{"或者询问现在门能打开吗"}
  r001["结果：dispatch"]
  start --> n001
  n001 -->|显示屏亮| n002
  n002 --> n003
  n003 --> n004
  n004 --> n005
  n005 -->|开门后照明灯仍不亮| n006
  n006 --> n007
  n007 --> n008
  n008 --> n009
  n009 -->|照明灯亮| n010
  n010 --> n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 13X600000000, 160100X01000, 160100X36000, 17O600000000, 17O700000000 | false |

## Source Trace

- Source slide: Slide 5, Slide 10, Slide 8, Slide 2
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_消毒柜故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-09/disinfection-cabinet-skill-pack-v1/skills/disinfection-cabinet-light-not-working.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
