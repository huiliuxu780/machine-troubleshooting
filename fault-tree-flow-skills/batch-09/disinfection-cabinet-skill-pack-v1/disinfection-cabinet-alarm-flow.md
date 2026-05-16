---
name: disinfection-cabinet-alarm-flow
device_type: 消毒柜
issue_type: 报警
source_batch: batch-09
source_file: zip-new-folder/新建文件夹/消毒柜故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "消毒柜"
  - "报警"
  - "蜂鸣"
  - "提示音"
---

# 消毒柜 - 报警

## Trigger Keywords

- 消毒柜
- 报警
- 蜂鸣
- 提示音

## Flow

```mermaid
flowchart TD
  start["报警"]
  n001{"稍用力将门往里推，看有没有报警声音了？"}
  n002["门打开时间长会有报警提醒，将门关好声音就消失了"]
  n003{"报警声音"}
  n004["安排工程师上门检查"]
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 --> n003
  n003 -->|报警声音| n004
  n004 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 138400000000 | false |

## Source Trace

- Source slide: Slide 2, Slide 13
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_消毒柜故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-09/disinfection-cabinet-skill-pack-v1/skills/disinfection-cabinet-alarm.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
