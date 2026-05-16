---
name: vacuum-cleaner-no-suction-flow
device_type: 吸尘器
issue_type: 不吸尘
source_batch: batch-02
source_file: source-ppts/raw/zip-new-folder/新建文件夹/吸尘器 V _1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "吸尘器"
  - "不吸尘"
  - "吸力小"
  - "堵塞"
---

# 吸尘器 - 不吸尘

## Trigger Keywords

- 吸尘器
- 不吸尘
- 吸力小
- 堵塞

## Flow

```mermaid
flowchart TD
  start["不吸尘"]
  n001["先建议清理尘盒和地刷"]
  n002{"尘盒清洁：取出尘盒、清空杂物、可水洗但必须晾干"}
  n003{"地刷清洁：从地刷侧面取出滚刷，用剪刀剪断并清洁缠绕线头和毛发"}
  n004{"询问是否可以吸毛发或纸屑"}
  n005{"不能吸毛发或纸屑时，源 PPT 指向登记服务；寄修方案为寄主机和地刷，维修方案为清洁、调整或更换地刷"}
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
| r001 | unknown | A30000000000 | false |

## Source Trace

- Source slide: Slide 5
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_吸尘器_V__1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-02/vacuum-cleaner-skill-pack-v1/skills/vacuum-cleaner-no-suction.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
