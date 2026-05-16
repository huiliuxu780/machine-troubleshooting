---
name: dishwasher-water-output-flow
device_type: 洗碗机
issue_type: 水路/出水问题
source_batch: batch-03
source_file: zip-1/1/GGN_洗碗机产品故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "洗碗机"
  - "水路/出水问题"
  - "出水"
  - "不出水"
  - "水量"
  - "水压"
  - "进水"
  - "排水"
---

# 洗碗机 - 水路/出水问题

## Trigger Keywords

- 洗碗机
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
  n001{"Page 15"}
  n002{"查看显示屏上是否有"}
  n003{"开头的代码或水龙头灯之类的图标显示？"}
  n004{"检查一下内腔底部的过滤网及过滤网下方的循环仓中是否有大块残渣堵塞，食物残渣会导致洗碗机排水受阻，将残留物先清理掉，然后长按"}
  n005{"复位键后关门"}
  n006["把机器内部的水排掉后再使用观察"]
  n007{"看一下机器程序是否结束？"}
  n008["机器程序还没有结束，内部是有水的，等程序结束再观察"]
  n009{"3-4"}
  n010["秒复位之后观察使用"]
  n011{"排掉，然后再进水工作"}
  n012["放心使用"]
  r001["结果：dispatch"]
  start --> n001
  n001 -->|Page 15| n002
  n002 --> n003
  n003 --> n004
  n004 --> n005
  n005 -->|复位键后关门| n006
  n006 --> n007
  n007 --> n008
  n008 --> n009
  n009 -->|3-4| n010
  n010 --> n011
  n011 -->|排掉，然后再进水工作| n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 17E000000000, A12200000000, A122X6000000, A122X7000000, A122X8000000, A122X9000000, A23100000000, A50000X81000, A50100000000, A501001A0000, A501001Y7000, A50100X36000, A50100X69000, A50100X81000 | true |

## Source Trace

- Source slide: Slide 14, Slide 23, Slide 2, Slide 6
- Original extracted text: `source-ppts/extracted-text/zip-1_1_GGN_洗碗机产品故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-03/dishwasher-skill-pack-v1/skills/dishwasher-water-output.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
