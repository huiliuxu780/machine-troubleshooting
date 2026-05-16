---
name: stand-mixer-noise-flow
device_type: 厨师机
issue_type: 声音问题
source_batch: batch-07
source_file: zip-new-folder/新建文件夹/厨师机_V_1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "厨师机"
  - "声音问题"
  - "声音"
  - "噪音"
  - "异响"
  - "振动"
---

# 厨师机 - 声音问题

## Trigger Keywords

- 厨师机
- 声音问题
- 声音
- 噪音
- 异响
- 振动

## Flow

```mermaid
flowchart TD
  start["声音问题"]
  n001{"是电机工作时的嗡嗡声还是其它的声音？"}
  n002["抱歉给带来不便，我来为安排服务"]
  n003["寄修方案"]
  r001["结果：unknown"]
  start --> n001
  n001 --> n002
  n002 --> n003
  n003 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | unknown | 148100000000 | false |

## Source Trace

- Source slide: Slide 6, Slide 2
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_厨师机_V_1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-07/stand-mixer-skill-pack-v1/skills/stand-mixer-noise.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
