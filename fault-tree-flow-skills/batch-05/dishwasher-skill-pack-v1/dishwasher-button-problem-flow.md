---
name: dishwasher-button-problem-flow
device_type: 洗碗机
issue_type: 按键问题
source_batch: batch-05
source_file: zip-new-folder/新建文件夹/11-洗碗机故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "洗碗机"
  - "按键问题"
  - "按键"
  - "触摸"
  - "面板"
---

# 洗碗机 - 按键问题

## Trigger Keywords

- 洗碗机
- 按键问题
- 按键
- 触摸
- 面板

## Flow

```mermaid
flowchart TD
  start["按键问题"]
  n001{"Internal"}
  n002["漂洗剂有助于机器的烘干，需要添加漂洗剂到机器里面，同时建议将漂洗剂设置调高至"]
  n003["用户表示使用了多效合一洗涤块，解释“三合一的清洁产品其烘干效果相对较差，建议使用单独的漂洗剂"]
  n004{"机器面板上是否带有晶蕾储存"}
  n005{"清新储存"}
  n006{"储存按键？"}
  n007{"无晶蕾储存或"}
  n008["如用户表示使用了多效合一洗涤块，解释“三合一的清洁产品其烘干效果相对较差，建议使用单独的漂洗剂”"]
  n009{"是餐具有水还是内腔侧壁或者碗篮上有水？"}
  n010{"内腔"}
  n011{"餐具是洗完当天就取出的还是第二天拿出来的？"}
  n012{"都有水"}
  r001["结果：dispatch"]
  start --> n001
  n001 -->|Internal| n002
  n002 --> n003
  n003 --> n004
  n004 --> n005
  n005 -->|清新储存| n006
  n006 --> n007
  n007 -->|无晶蕾储存或| n008
  n008 --> n009
  n009 --> n010
  n010 -->|内腔| n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 130000000000, 15002W00000, 15002X000000, 1500H8000000, 1500R4000000, 160100112000, 16B400XQ3000, 17E000000Y42, 690100000000, 690200000000, 6902I7000000, 6902R3000000, 6902Y4000000, 6902Y5000000, 693000000000, 694200000000, 698A00000000, 69C100000000, A11000000000, A23100000000, A233C4000000 | false |

## Source Trace

- Source slide: Slide 2, Slide 7, Slide 17, Slide 19
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_11-洗碗机故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-05/dishwasher-skill-pack-v1/skills/dishwasher-button-problem.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
