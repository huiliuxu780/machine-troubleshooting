---
name: installation-guide-installation-operation-flow
device_type: 安装操作指南
issue_type: 安装操作
source_batch: batch-07
source_file: zip-new-folder/新建文件夹/各产品组安装操作指南-new.pptx
needs_source_confirmation: true
entry_keywords:
  - "安装操作指南"
  - "安装操作"
  - "安装"
  - "拆卸"
  - "操作指南"
---

# 安装操作指南 - 安装操作

## Trigger Keywords

- 安装操作指南
- 安装操作
- 安装
- 拆卸
- 操作指南

## Flow

```mermaid
flowchart TD
  start["安装操作"]
  n001{"橱柜"}
  n002{"的散热孔"}
  n003{"开好了吗？"}
  n004{"开好了"}
  n005{"有没有在相邻的橱柜里安装好电源插座"}
  n006{"由于有些烤箱需要"}
  n007{"安的，是按照机器规格做的吗？"}
  n008{""}
  n009{"已经做完保洁了吗？为防止装修粉尘落入机器导致机器受损，建议保洁之后再预约安装"}
  n010["这个规格确实不能安装，先联系电工调整哦"]
  n011{"此外，为"}
  n012["防止装修粉尘落入机器导致机器受损，建议保洁之后再安装哦"]
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 -->|的散热孔| n003
  n003 --> n004
  n004 -->|开好了| n005
  n005 --> n006
  n006 -->|由于有些烤箱需要| n007
  n007 --> n008
  n008 --> n009
  n009 --> n010
  n010 --> n011
  n011 -->|此外，为| n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | HB233ABS1W, HB313ABS0W | false |

## Source Trace

- Source slide: Slide 8, Slide 5, Slide 1, Slide 2
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_各产品组安装操作指南-new.md`
- Original generated skill: `machine-troubleshooting-skills/batch-07/installation-guide-skill-pack-v1/skills/installation-guide-installation-operation.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
