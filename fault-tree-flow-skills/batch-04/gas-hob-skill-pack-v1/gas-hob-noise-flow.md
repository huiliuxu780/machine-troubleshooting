---
name: gas-hob-noise-flow
device_type: 燃气灶
issue_type: 声音问题
source_batch: batch-04
source_file: zip-1/1/GGN_燃气灶故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "燃气灶"
  - "声音问题"
  - "噪音"
  - "异响"
---

# 燃气灶 - 声音问题

## Trigger Keywords

- 燃气灶
- 声音问题
- 噪音
- 异响

## Flow

```mermaid
flowchart TD
  start["声音问题"]
  n001{"是“砰砰”声、报警声还是其他的声音？"}
  n002{"声音来自点火，关火，还是燃烧时？"}
  n003{"、点火"}
  n004{"其他声音"}
  n005["安排人员上门检查"]
  n006{"检查一下是不是锅具底部直接压在了炉头上？"}
  n007{"每次都有声音还是偶尔能听到？"}
  n008{"燃烧时"}
  n009["这是出火孔堵住导致的，建议在大锅架上放个小锅架（或炒锅架）再试试"]
  n010{"砰砰声"}
  n011["这可能和气源有关，继续使用观察一段时间，如持续出现联系"]
  n012{"噗噗声"}
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 --> n003
  n003 -->|、点火| n004
  n004 -->|其他声音| n005
  n005 --> n006
  n006 --> n007
  n007 --> n008
  n008 -->|燃烧时| n009
  n009 --> n010
  n010 -->|砰砰声| n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 140000000000, 19000000000, C2X100000000, C2X120000000 | false |

## Source Trace

- Source slide: Slide 5, Slide 18, Slide 1, Slide 2
- Original extracted text: `source-ppts/extracted-text/zip-1_1_GGN_燃气灶故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-04/gas-hob-skill-pack-v1/skills/gas-hob-noise.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
