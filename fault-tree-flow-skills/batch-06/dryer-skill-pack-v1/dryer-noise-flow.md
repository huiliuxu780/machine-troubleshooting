---
name: dryer-noise-flow
device_type: 干衣机
issue_type: 声音问题
source_batch: batch-06
source_file: zip-new-folder/新建文件夹/6.干衣机故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "干衣机"
  - "声音问题"
  - "声音"
  - "噪音"
  - "异响"
  - "振动"
---

# 干衣机 - 声音问题

## Trigger Keywords

- 干衣机
- 声音问题
- 声音
- 噪音
- 异响
- 振动

## Flow

```mermaid
flowchart TD
  start["声音问题"]
  n001{"烘干过程中会有呼呼声、嗡嗡声，听到的是什么声音？"}
  n002{"呼呼声"}
  n003{"噪音"}
  n004["机器工作时需要通风，会发出呼呼声。不用担心"]
  n005["冷凝水盒中的过滤器，自动清洁过程中会发出咔嗒声。不用担心"]
  n006["冷凝水通过抽水泵抽入到冷凝水盒中，会发出排水声。不用担心"]
  n007["安排工程师上门检查机器"]
  n008{"不通电"}
  n009["通电桶不转"]
  n010{"话术"}
  n011["某些程序或者设置下，为了实现快速烘干（比如选择了提速附加功能），压缩机在程序的部分工作阶段会高速运转，此时可能会产生较大的声音"]
  n012{"提醒"}
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 -->|呼呼声| n003
  n003 -->|噪音| n004
  n004 --> n005
  n005 --> n006
  n006 --> n007
  n007 --> n008
  n008 -->|不通电| n009
  n009 --> n010
  n010 -->|话术| n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 11A200000000, 140000000000, 144000000000, 170000000000, A1X100000000 | false |

## Source Trace

- Source slide: Slide 7, Slide 2, Slide 3, Slide 8
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_6.干衣机故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-06/dryer-skill-pack-v1/skills/dryer-noise.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
