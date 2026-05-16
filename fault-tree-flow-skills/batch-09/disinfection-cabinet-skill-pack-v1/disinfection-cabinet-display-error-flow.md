---
name: disinfection-cabinet-display-error-flow
device_type: 消毒柜
issue_type: 显示异常
source_batch: batch-09
source_file: zip-new-folder/新建文件夹/消毒柜故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "消毒柜"
  - "显示异常"
  - "故障代码"
  - "E代码"
  - "E 代码"
  - "异常显示"
  - "显示"
---

# 消毒柜 - 显示异常

## Trigger Keywords

- 消毒柜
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
  n001{"没有关到位"}
  n002["建议重新摆正餐具后关上"]
  n003{"重新关门机器仍不能工作"}
  n004["可能是门没有关好造成的，建议继续观察使用"]
  n005["转"]
  n006{"显示屏亮"}
  n007["机器是正常的，建议"]
  n008["观察使用"]
  n009{"任意按一个按键，看显示屏是否会亮？"}
  n010{"开门后照明灯仍不亮"}
  n011["安排工程师上门检查"]
  n012["转“"]
  r001["结果：dispatch"]
  start --> n001
  n001 -->|没有关到位| n002
  n002 --> n003
  n003 -->|重新关门机器仍不能工作| n004
  n004 --> n005
  n005 --> n006
  n006 -->|显示屏亮| n007
  n007 --> n008
  n008 --> n009
  n009 --> n010
  n010 -->|开门后照明灯仍不亮| n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 1500H8000000, 160100X36000, 17O700000000 | false |

## Source Trace

- Source slide: Slide 2, Slide 4, Slide 5, Slide 9
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_消毒柜故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-09/disinfection-cabinet-skill-pack-v1/skills/disinfection-cabinet-display-error.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
