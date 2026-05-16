---
name: washer-dryer-water-output-flow
device_type: 洗衣机/洗干一体机
issue_type: 水路/出水问题
source_batch: batch-08
source_file: zip-new-folder/新建文件夹/壁挂式洗衣机故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "洗衣机/洗干一体机"
  - "水路/出水问题"
  - "出水"
  - "不出水"
  - "水量"
  - "水压"
  - "进水"
  - "排水"
---

# 洗衣机/洗干一体机 - 水路/出水问题

## Trigger Keywords

- 洗衣机/洗干一体机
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
  n001{"热气、白烟、焦糊味"}
  n002["不工作：通电筒不转"]
  n003{"机器有没有进水？"}
  n004{"提醒"}
  n005["安排工程师上门检查"]
  n006{"1-2"}
  n007["分钟的排水阶段，建议多观察几分钟看看筒能不能转起来"]
  n008["单脱水筒不转"]
  n009["跳转：不工作：通电不进水"]
  n010["进水筒不转"]
  n011{"-Drum not turning"}
  n012["筒不转"]
  r001["结果：dispatch"]
  start --> n001
  n001 -->|热气、白烟、焦糊味| n002
  n002 --> n003
  n003 --> n004
  n004 -->|提醒| n005
  n005 --> n006
  n006 -->|1-2| n007
  n007 --> n008
  n008 --> n009
  n009 --> n010
  n010 --> n011
  n011 -->|-Drum not turning| n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 130000000000, 17E000000000, 17E000000Y31, A18000000000, A1X100000000, A1X1Y1000000 | false |

## Source Trace

- Source slide: Slide 1, Slide 5, Slide 7, Slide 12
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_壁挂式洗衣机故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-08/washer-dryer-skill-pack-v1/skills/washer-dryer-water-output.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
