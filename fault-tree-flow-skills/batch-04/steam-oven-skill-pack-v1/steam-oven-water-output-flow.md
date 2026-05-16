---
name: steam-oven-water-output-flow
device_type: 蒸箱
issue_type: 水路/出水问题
source_batch: batch-04
source_file: zip-1/1/GGN_蒸箱故障树_V1.1.pptx
needs_source_confirmation: true
entry_keywords:
  - "蒸箱"
  - "水路/出水问题"
  - "出水"
  - "不出水"
  - "水量"
  - "水压"
  - "进水"
  - "排水"
---

# 蒸箱 - 水路/出水问题

## Trigger Keywords

- 蒸箱
- 水路/出水问题
- 出水
- 不出水
- 水量
- 水压
- 进水
- 排水

## Flow

```mermaid
flowchart TD
  start["水路/出水问题"]
  n001{"按键无反应"}
  n002["机器是正常的，建议再观察使用"]
  n003{"检查家中其它电源插座是否有电？"}
  n004["联系电工或物业检查电路后，再试一下机器"]
  n005["为安排工程师上门服务"]
  n006{"分钟之后在通电"}
  n007["建议再观察使用"]
  n008{"机器内部有加热的声音和蒸汽吗？"}
  n009["机器正在工作，当内部温度达到设定温度后，设置的工作时间才会倒计时。建议再观察使用"]
  n010{"通电但不启动"}
  n011["跳转到“显示"]
  n012{"显示屏或机器操作面板上显示什么内容？"}
  r001["结果：dispatch"]
  start --> n001
  n001 -->|按键无反应| n002
  n002 --> n003
  n003 --> n004
  n004 --> n005
  n005 --> n006
  n006 -->|分钟之后在通电| n007
  n007 --> n008
  n008 --> n009
  n009 --> n010
  n010 -->|通电但不启动| n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 11A200000000, 130000000000, 17E000000000, 17E000000AA5, 17E000000Y06, 17E000000Y29 | true |

## Source Trace

- Source slide: Slide 2, Slide 3, Slide 4, Slide 6
- Original extracted text: `source-ppts/extracted-text/zip-1_1_GGN_蒸箱故障树_V1.1.md`
- Original generated skill: `machine-troubleshooting-skills/batch-04/steam-oven-skill-pack-v1/skills/steam-oven-water-output.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
