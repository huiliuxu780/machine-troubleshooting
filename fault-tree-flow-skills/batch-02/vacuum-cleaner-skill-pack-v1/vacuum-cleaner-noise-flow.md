---
name: vacuum-cleaner-noise-flow
device_type: 吸尘器
issue_type: 噪音
source_batch: batch-02
source_file: source-ppts/raw/zip-new-folder/新建文件夹/吸尘器 V _1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "吸尘器"
  - "噪音"
  - "异响"
  - "声音大"
---

# 吸尘器 - 噪音

## Trigger Keywords

- 吸尘器
- 噪音
- 异响
- 声音大

## Flow

```mermaid
flowchart TD
  start["噪音"]
  n001{"询问用户是觉得声音比以前大，还是出现其他异响"}
  n002["尖锐/碰撞声：源 PPT 指向派工/登记服务"]
  n003{"电机工作会有嗡嗡声，档速不同声音大小不同"}
  n004["声音比以前大：建议清洁尘盒和地刷，可能是尘盒满或毛发缠绕"]
  n005{"不接受解释或清洁后仍异常：登记服务；寄修方案为寄主机和地刷，维修方案为更换主机"}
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
| r001 | unknown | 140000000000 | false |

## Source Trace

- Source slide: Slide 4
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_吸尘器_V__1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-02/vacuum-cleaner-skill-pack-v1/skills/vacuum-cleaner-noise.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
