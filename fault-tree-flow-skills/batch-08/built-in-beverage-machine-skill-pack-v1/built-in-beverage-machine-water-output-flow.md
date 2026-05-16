---
name: built-in-beverage-machine-water-output-flow
device_type: 嵌饮机
issue_type: 水路/出水问题
source_batch: batch-08
source_file: zip-new-folder/新建文件夹/嵌饮机故障树 V_1.00.pptx
needs_source_confirmation: true
entry_keywords:
  - "嵌饮机"
  - "水路/出水问题"
  - "出水"
  - "不出水"
  - "水量"
  - "水压"
  - "进水"
  - "排水"
---

# 嵌饮机 - 水路/出水问题

## Trigger Keywords

- 嵌饮机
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
  n001{"机器端还是净水龙头端出水不稳？"}
  n002{"净水龙头端"}
  n003{"是否和机器端同时在放水"}
  n004{"机器端"}
  n005["派工"]
  n006{"是机器端还是净水龙头端出水不稳"}
  n007["机器端→ 热水比冷水小，解释正常，其他情况派工"]
  n008{"净水龙头端→ 是否和机器端同时在放水→同时放：建议先关闭其中一端，以保证能正常出水"}
  n009["单独一路：派工"]
  n010{"是哪个程序水量小？"}
  n011{"常温程序"}
  n012["建议先关闭其中一端，以保证能正常出水"]
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 -->|净水龙头端| n003
  n003 --> n004
  n004 -->|机器端| n005
  n005 --> n006
  n006 --> n007
  n007 --> n008
  n008 --> n009
  n009 --> n010
  n010 --> n011
  n011 -->|常温程序| n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 17E000000E04, 17E000000E07, 17E000000E12, 17E000000E13, 17E000000E16, 17E000000E18, 17E000000E21, A303U2000000, E000000E01, E000000E02, E000000E03, E000000E05, E000000E06, E000000E08, E000000E09, E000000E11, E000000E14, E000000E15, E000000E17, E000000E19 | false |

## Source Trace

- Source slide: Slide 2, Slide 5, Slide 7, Slide 14
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_嵌饮机故障树_V_1.00.md`
- Original generated skill: `machine-troubleshooting-skills/batch-08/built-in-beverage-machine-skill-pack-v1/skills/built-in-beverage-machine-water-output.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
