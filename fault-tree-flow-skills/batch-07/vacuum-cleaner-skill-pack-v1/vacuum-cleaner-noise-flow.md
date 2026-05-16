---
name: vacuum-cleaner-noise-flow
device_type: 吸尘器
issue_type: 声音问题
source_batch: batch-07
source_file: zip-new-folder/新建文件夹/吸尘器 V _1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "吸尘器"
  - "声音问题"
  - "声音"
  - "噪音"
  - "异响"
  - "振动"
---

# 吸尘器 - 声音问题

## Trigger Keywords

- 吸尘器
- 声音问题
- 声音
- 噪音
- 异响
- 振动

## Flow

```mermaid
flowchart TD
  start["声音问题"]
  n001{"是觉得声音比以前大还是出现了其他异响？"}
  n002{"如确认是尖锐"}
  n003["碰撞的声音，则派工"]
  n004{"吸尘器"}
  n005["被毛发缠绕，建议清理可能是尘盒满，或者地刷一下"]
  n006["登记服务"]
  n007["寄修方案：寄主"]
  n008{"机身、把手或者电池处是否都对接好了"}
  n009{"盒满"}
  n010["了可能会导致机器不工作，建议"]
  n011{"机器是完全没有反映还是工作了一分钟左右就停了？"}
  n012["转至“无法充电”"]
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 --> n003
  n003 --> n004
  n004 -->|吸尘器| n005
  n005 --> n006
  n006 --> n007
  n007 --> n008
  n008 --> n009
  n009 -->|盒满| n010
  n010 --> n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 140000000000, 17X000000000, A30000000000 | false |

## Source Trace

- Source slide: Slide 4, Slide 2, Slide 3, Slide 5
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_吸尘器_V__1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-07/vacuum-cleaner-skill-pack-v1/skills/vacuum-cleaner-noise.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
