---
name: built-in-beverage-machine-noise-flow
device_type: 嵌饮机
issue_type: 声音问题
source_batch: batch-08
source_file: zip-new-folder/新建文件夹/嵌饮机故障树 V_1.00.pptx
needs_source_confirmation: true
entry_keywords:
  - "嵌饮机"
  - "声音问题"
  - "声音"
  - "噪音"
  - "异响"
  - "振动"
---

# 嵌饮机 - 声音问题

## Trigger Keywords

- 嵌饮机
- 声音问题
- 声音
- 噪音
- 异响
- 振动

## Flow

```mermaid
flowchart TD
  start["声音问题"]
  n001{"听到的是什么样的声音？"}
  n002{"其他声音"}
  n003{"水流声"}
  n004["派工"]
  n005{"的机器带冰水功能吗？"}
  n006{"嗡嗡声"}
  n007{"你听到的声音是几分钟响一次还是每隔几个小时"}
  n008{"小时）响一次？"}
  n009{"几分钟响一次"}
  n010{"显示什么样的图标或代码？"}
  n011{"其他显示"}
  n012{"停水"}
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 -->|其他声音| n003
  n003 -->|水流声| n004
  n004 --> n005
  n005 --> n006
  n006 -->|嗡嗡声| n007
  n007 --> n008
  n008 --> n009
  n009 -->|几分钟响一次| n010
  n010 --> n011
  n011 -->|其他显示| n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 138400000000, 140000000000, 16B400XQ3000, A18000000000, A28800000000, WBB8060B1C, WBB8060B2C, WBB8060C1C, WBB8060C2C, WBB806AC1C, WS7060BB1C, WS7060BC1C, WS7061BB1C, WS7061BC1C, WS706SBC1C | false |

## Source Trace

- Source slide: Slide 2, Slide 4, Slide 11, Slide 13
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_嵌饮机故障树_V_1.00.md`
- Original generated skill: `machine-troubleshooting-skills/batch-08/built-in-beverage-machine-skill-pack-v1/skills/built-in-beverage-machine-noise.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
