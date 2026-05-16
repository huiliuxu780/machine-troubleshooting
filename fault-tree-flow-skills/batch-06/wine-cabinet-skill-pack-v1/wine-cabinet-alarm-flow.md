---
name: wine-cabinet-alarm-flow
device_type: 酒柜
issue_type: 报警
source_batch: batch-06
source_file: zip-new-folder/新建文件夹/4.酒柜故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "酒柜"
  - "报警"
  - "蜂鸣"
  - "提示音"
---

# 酒柜 - 报警

## Trigger Keywords

- 酒柜
- 报警
- 蜂鸣
- 提示音

## Flow

```mermaid
flowchart TD
  start["报警"]
  n001{"显示屏 上“报警”字符是否亮起？"}
  n002["安排工程师上门检查"]
  n003["可能是冰箱内部温度升高引起的（如“停过电”或一次放入过多待冷却的食物），建议在观察"]
  n004{"需要配件"}
  n005["拔掉电源"]
  n006["分钟后重新通电，再观察一下"]
  n007["跳转“"]
  n008{"冰箱是否为刚通电使用呢？"}
  n009["这是正常的，放心使用"]
  n010["这是门未关好的提示。检查一下抽屉、玻璃搁盘、食物是不是挡住关门了，重新调整把门关好即可"]
  n011{"门是关好的"}
  n012["重新调整把门关好即可，接受观察"]
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 --> n003
  n003 --> n004
  n004 -->|需要配件| n005
  n005 --> n006
  n006 --> n007
  n007 --> n008
  n008 --> n009
  n009 --> n010
  n010 --> n011
  n011 -->|门是关好的| n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 126000000000, 131500000000, 1384V9000000, 160100X44000, 17X100000000, A12200000000, A50100000000, B2C200000000, B42000000000 | false |

## Source Trace

- Source slide: Slide 6, Slide 2, Slide 7, Slide 8
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_4.酒柜故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-06/wine-cabinet-skill-pack-v1/skills/wine-cabinet-alarm.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
