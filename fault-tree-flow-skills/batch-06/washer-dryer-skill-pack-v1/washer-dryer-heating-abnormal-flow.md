---
name: washer-dryer-heating-abnormal-flow
device_type: 洗衣机/洗干一体机
issue_type: 加热异常
source_batch: batch-06
source_file: zip-new-folder/新建文件夹/5.洗衣机、洗干一体机故障树_V1.01.pptx
needs_source_confirmation: true
entry_keywords:
  - "洗衣机/洗干一体机"
  - "加热异常"
  - "不加热"
  - "加热慢"
  - "加热过度"
  - "加热不均"
---

# 洗衣机/洗干一体机 - 加热异常

## Trigger Keywords

- 洗衣机/洗干一体机
- 加热异常
- 不加热
- 加热慢
- 加热过度
- 加热不均

## Flow

```mermaid
flowchart TD
  start["加热异常"]
  n001{"烘干问题:不烘干/程序不运行"}
  n002["不工作：通电筒不转"]
  r001["结果：unknown"]
  start --> n001
  n001 -->|烘干问题:不烘干/程序不运行| n002
  n002 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | unknown | A11000000000 | false |

## Source Trace

- Source slide: Slide 1, Slide 21
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_5.洗衣机_洗干一体机故障树_V1.01.md`
- Original generated skill: `machine-troubleshooting-skills/batch-06/washer-dryer-skill-pack-v1/skills/washer-dryer-heating-abnormal.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
