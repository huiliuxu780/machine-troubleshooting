---
name: dishwasher-noise-flow
device_type: 洗碗机
issue_type: 声音问题
source_batch: batch-05
source_file: zip-new-folder/新建文件夹/11-洗碗机故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "洗碗机"
  - "声音问题"
  - "声音"
  - "噪音"
  - "异响"
  - "振动"
---

# 洗碗机 - 声音问题

## Trigger Keywords

- 洗碗机
- 声音问题
- 声音
- 噪音
- 异响
- 振动

## Flow

```mermaid
flowchart TD
  start["声音问题"]
  n001{"听到的是机器运行时的嗡嗡声还是关门时的咯吱声？"}
  n002["派工"]
  n003{"是洗涤程序开始时还是过程中还是结束时听到的声音还是在程序结束后听到的声音？"}
  n004{"开门的声音"}
  n005{"泵工作的声音"}
  n006{"查看显示屏上是否有"}
  n007{"开头的代码或水龙头灯之类的图标显示？"}
  n008{"没有"}
  n009["程序还未结束，机器在一些时间会进行排水，会听到泵运转的声音，放心使用"]
  n010{"关闭车门时发出噪音"}
  n011["跳转到“显示"]
  n012{"Page 6"}
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 --> n003
  n003 --> n004
  n004 -->|开门的声音| n005
  n005 -->|泵工作的声音| n006
  n006 --> n007
  n007 --> n008
  n008 -->|没有| n009
  n009 --> n010
  n010 -->|关闭车门时发出噪音| n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 11A200000000, 140000000000, 1400000002X1, 1400000002X3, 148100000000, 160100XH1000, 6902R3000000, 6902Y5000000, 693000000000, 69C100000000, 69D000000000, A18000000000, A1802E000000, A180X2000000, A180X3000000, A180X4000000 | false |

## Source Trace

- Source slide: Slide 16, Slide 2, Slide 4, Slide 13
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_11-洗碗机故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-05/dishwasher-skill-pack-v1/skills/dishwasher-noise.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
