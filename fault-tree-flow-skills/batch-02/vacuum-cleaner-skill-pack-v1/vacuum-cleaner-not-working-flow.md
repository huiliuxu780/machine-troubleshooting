---
name: vacuum-cleaner-not-working-flow
device_type: 吸尘器
issue_type: 不工作
source_batch: batch-02
source_file: source-ppts/raw/zip-new-folder/新建文件夹/吸尘器 V _1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "吸尘器"
  - "不工作"
  - "不通电"
---

# 吸尘器 - 不工作

## Trigger Keywords

- 吸尘器
- 不工作
- 不通电

## Flow

```mermaid
flowchart TD
  start["不工作"]
  n001{"适用于无线（手持/立式）吸尘器，型号前缀包括 BCH、BBH、BBS"}
  n002{"先确认机器是完全没有反应还是工作一分钟左右就停"}
  n003["工作一会儿就停：源 PPT 跳转“无法充电”，并提醒电池衰减"]
  n004["完全没有反应：检查机身、把手或电池是否对接好，重新组装至听到“咔哒”声"]
  n005["尘盒满可能导致不工作，建议清洁尘盒"]
  n006{"仍不工作：登记服务，寄修方案为寄主机和地刷，维修方案为更换主机"}
  r001["结果：unknown"]
  start --> n001
  n001 --> n002
  n002 --> n003
  n003 --> n004
  n004 --> n005
  n005 --> n006
  n006 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | unknown | 17X000000000 | false |

## Source Trace

- Source slide: Slide 3
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_吸尘器_V__1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-02/vacuum-cleaner-skill-pack-v1/skills/vacuum-cleaner-not-working.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
