---
name: refrigeration-product-alarm-flow
device_type: 制冷产品
issue_type: 报警
source_batch: batch-03
source_file: zip-1/1/GGN_制冷产品故障树_V1.1.pptx
needs_source_confirmation: true
entry_keywords:
  - "制冷产品"
  - "报警"
  - "蜂鸣"
  - "提示音"
---

# 制冷产品 - 报警

## Trigger Keywords

- 制冷产品
- 报警
- 蜂鸣
- 提示音

## Flow

```mermaid
flowchart TD
  start["报警"]
  n001{"显示屏 上“报警”字符"}
  n002{"报警提示图标是否亮起？"}
  n003["安排工程师上门检查"]
  n004["可能是冰箱内部温度升高引起的（如“停过电”或一次放入过多待冷却的食物），建议在观察"]
  n005{"需要配件"}
  n006["拔掉电源"]
  n007["分钟后重新通电，再观察一下"]
  n008["跳转“"]
  n009{"冰箱是否为刚通电使用呢？"}
  n010["这是正常的，放心使用"]
  n011["这是门未关好的提示。检查一下抽屉、玻璃搁盘、食物是不是挡住关门了，重新调整把门关好即可"]
  n012{"门是关好的"}
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 --> n003
  n003 --> n004
  n004 --> n005
  n005 -->|需要配件| n006
  n006 --> n007
  n007 --> n008
  n008 --> n009
  n009 --> n010
  n010 --> n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 11A200000000, 126000000000, 130000000000, 131500000000, 1384V7000000, 13X600000000, 160100X44000, 17E0000000LO, 17X100000000, B1A000000000 | true |

## Source Trace

- Source slide: Slide 5, Slide 2, Slide 10, Slide 21
- Original extracted text: `source-ppts/extracted-text/zip-1_1_GGN_制冷产品故障树_V1.1.md`
- Original generated skill: `machine-troubleshooting-skills/batch-03/refrigeration-product-skill-pack-v1/skills/refrigeration-product-alarm.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
