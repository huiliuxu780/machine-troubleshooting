---
name: planter-seed-not-germinating-flow
device_type: 种植机
issue_type: 种子不发芽
source_batch: batch-09
source_file: zip-new-folder/新建文件夹/种植机V_1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "种植机"
  - "种子不发芽"
  - "萌芽期"
  - "18°-25°"
  - "岩棉"
---

# 种植机 - 种子不发芽

## Trigger Keywords

- 种植机
- 种子不发芽
- 萌芽期
- 18°-25°
- 岩棉

## Flow

```mermaid
flowchart TD
  start["种子不发芽"]
  n001{"这个温度对于植物来说太冷"}
  n002["太热了，建议放在合适的室温中"]
  n003{"胶囊上部的贴纸是否完全撕去？"}
  n004{"种子"}
  n005{"胶囊的"}
  n006{"生长环境是否控制在"}
  n007{"18°-25°"}
  n008{"之间？"}
  n009{"种植中"}
  n010{"已撕"}
  n011{"查看一下岩棉是否湿润？"}
  n012["建议先将上面的贴纸撕掉，重新放入机器后待观察使用"]
  r001["结果：dispatch"]
  start --> n001
  n001 -->|这个温度对于植物来说太冷| n002
  n002 --> n003
  n003 --> n004
  n004 --> n005
  n005 -->|胶囊的| n006
  n006 --> n007
  n007 -->|18°-25°| n008
  n008 --> n009
  n009 -->|种植中| n010
  n010 -->|已撕| n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 160100000000, 17X000000000, 184000000000 | true |

## Source Trace

- Source slide: Slide 4, Slide 2, Slide 5
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_种植机V_1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-09/planter-skill-pack-v1/skills/planter-seed-not-germinating.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
