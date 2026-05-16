---
name: disinfection-cabinet-button-problem-flow
device_type: 消毒柜
issue_type: 按键问题
source_batch: batch-09
source_file: zip-new-folder/新建文件夹/消毒柜故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "消毒柜"
  - "按键问题"
  - "按键"
  - "触摸"
  - "面板"
---

# 消毒柜 - 按键问题

## Trigger Keywords

- 消毒柜
- 按键问题
- 按键
- 触摸
- 面板

## Flow

```mermaid
flowchart TD
  start["按键问题"]
  n001{"操作按键时能不能听到按键音？"}
  n002{"接受清洁操作面板"}
  n003{"按键没有反应"}
  n004{"检查按键面板上是否有水渍或者脏物，用干抹布擦干净之后再试一试"}
  n005{"有按键音"}
  n006{"清洁面板后仍不灵敏"}
  n007["机器是正常的，建议"]
  n008["观察使用"]
  n009{"显示屏是否有童锁"}
  n010{"显示？"}
  n011{"开启童锁"}
  n012{"秒钟就能解锁"}
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 -->|接受清洁操作面板| n003
  n003 -->|按键没有反应| n004
  n004 --> n005
  n005 -->|有按键音| n006
  n006 -->|清洁面板后仍不灵敏| n007
  n007 --> n008
  n008 --> n009
  n009 --> n010
  n010 --> n011
  n011 -->|开启童锁| n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 1500H8000000, 160100X10000, 17O700000000 | false |

## Source Trace

- Source slide: Slide 9, Slide 12, Slide 2, Slide 5
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_消毒柜故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-09/disinfection-cabinet-skill-pack-v1/skills/disinfection-cabinet-button-problem.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
