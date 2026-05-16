---
name: refrigerator-noise-flow
device_type: 冰箱
issue_type: 噪音
source_batch: batch-01
source_file: source-ppts/raw/zip-new-folder/新建文件夹/1.普通冰箱故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "冰箱"
  - "噪音"
  - "异响"
  - "声音大"
---

# 冰箱 - 噪音

## Trigger Keywords

- 冰箱
- 噪音
- 异响
- 声音大

## Flow

```mermaid
flowchart TD
  start["噪音"]
  n001{"先解释冰箱运行中可能存在压缩机嗡嗡声、气流/水流声、风扇声"}
  n002{"询问声音是持续一段时间还是偶尔一声"}
  n003{"询问是否属于夜间环境安静导致的感知变大"}
  n004{"源 PPT 标记部分噪音分支已有视频，部分为视频无需"}
  n005["源 PPT 包含 ACC、派工、用户接受/不接受分支；精确连接需视觉复核"]
  r001["结果：unknown"]
  start --> n001
  n001 --> n002
  n002 --> n003
  n003 --> n004
  n004 --> n005
  n005 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | unknown | 140000000000, 144000000000, 140020000000 | false |

## Source Trace

- Source slide: Slide 6
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_1.普通冰箱故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-01/refrigerator-skill-pack-v1/skills/refrigerator-noise.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
