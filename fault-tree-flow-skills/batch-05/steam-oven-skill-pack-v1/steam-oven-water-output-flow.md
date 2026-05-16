---
name: steam-oven-water-output-flow
device_type: 蒸箱
issue_type: 水路/出水问题
source_batch: batch-05
source_file: zip-new-folder/新建文件夹/09-蒸箱故障树_V1.0.pptx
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
  n001{"机器哪个部位有水？"}
  n002{"底部的圆盘内（蒸发皿内"}
  n003["烹饪结束后，内腔底部的圆盘内（蒸发皿）有水是正常的，建议每次使用后用海绵吸干，以免下次使用时有可能出现溢水的情况"]
  n004{"水箱加满后使用了多长时间？（也可以询问运行多久就提示缺水"}
  n005["跳转"]
  n006{"耗水快"}
  n007["派工"]
  n008{"分钟及以上"}
  n009["把出水口处的塞子按一下，如仍漏水安排工程师上门检查"]
  n010["跳转至自购配件"]
  n011{"看一下水箱哪个位置漏水"}
  n012{"出水口处"}
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 -->|底部的圆盘内（蒸发皿内| n003
  n003 --> n004
  n004 --> n005
  n005 --> n006
  n006 -->|耗水快| n007
  n007 --> n008
  n008 -->|分钟及以上| n009
  n009 --> n010
  n010 --> n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 11A200000000, 130000000000, 1500Q4000000, 17E000000000, 17E00000000C, 17E0000000F8, 17E000000E11, 17E000000Y06, 17E000000Y29, 17E000000Y39, A12200000000, A50100000000, A50100163000 | true |

## Source Trace

- Source slide: Slide 8, Slide 2, Slide 3, Slide 4
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_09-蒸箱故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-05/steam-oven-skill-pack-v1/skills/steam-oven-water-output.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
