---
name: steam-oven-door-problem-flow
device_type: 蒸箱
issue_type: 门问题
source_batch: batch-08
source_file: zip-new-folder/新建文件夹/抽屉蒸箱_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "蒸箱"
  - "门问题"
  - "门打不开"
  - "门关不上"
  - "门关不严"
  - "门体"
  - "门"
---

# 蒸箱 - 门问题

## Trigger Keywords

- 蒸箱
- 门问题
- 门打不开
- 门关不上
- 门关不严
- 门体
- 门

## Flow

```mermaid
flowchart TD
  start["门问题"]
  n001{"机器哪个部位有水？"}
  n002{"底部的圆盘内（蒸发皿内"}
  n003{"内腔底部少量积水"}
  n004["烹饪结束后，内腔底部的圆盘内（蒸发皿）有水是正常的，建议每次使用后用海绵吸干，以免下次使用时有可能出现溢水的情况"]
  n005{"水箱漏水"}
  n006["把出水口处的塞子按一下，如仍漏水安排工程师上门检查"]
  n007["跳转至自购配件"]
  n008{"看一下水箱哪个位置漏水"}
  n009{"出水口处"}
  n010{"冷凝水"}
  n011{"检查一下蒸发皿处有没有水垢，如果有的话建议先使用除垢片清除水垢，然后在使用蒸制模式试一下"}
  n012{"接受"}
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 -->|底部的圆盘内（蒸发皿内| n003
  n003 -->|内腔底部少量积水| n004
  n004 --> n005
  n005 -->|水箱漏水| n006
  n006 --> n007
  n007 --> n008
  n008 --> n009
  n009 -->|出水口处| n010
  n010 -->|冷凝水| n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 1500Q4000000, 160100XK2000, 690200000000, A12200000000, A50000000000, A50100000000, A50100163000 | true |

## Source Trace

- Source slide: Slide 7, Slide 18, Slide 22, Slide 2
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_抽屉蒸箱_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-08/steam-oven-skill-pack-v1/skills/steam-oven-door-problem.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
