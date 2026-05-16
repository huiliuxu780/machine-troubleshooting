---
name: coffee-machine-water-tank-detection-flow
device_type: 咖啡机
issue_type: 检测不到水箱/水
source_batch: batch-03
source_file: zip-1/1/GGN_家用小电器(咖啡机)故障树_V1.1.pptx
needs_source_confirmation: true
entry_keywords:
  - "咖啡机"
  - "检测不到水箱/水"
  - "检测不到水箱"
  - "检测不到水"
  - "水箱"
  - "Water tank empty"
---

# 咖啡机 - 检测不到水箱/水

## Trigger Keywords

- 咖啡机
- 检测不到水箱/水
- 检测不到水箱
- 检测不到水
- 水箱
- Water tank empty

## Flow

```mermaid
flowchart TD
  start["检测不到水箱/水"]
  n001{"水箱中是否有足够的水？"}
  n002{"操作"}
  n003["可能是水箱中检测水量的灰黑色色浮标卡住了，建议把水倒掉之后，上下摇晃水箱，看到浮标活动之后再尝试"]
  n004{"是检测不到水箱还是检测不到水？"}
  n005["可能水箱没有放到位，建议取出水箱重新摆放，再尝试打咖啡"]
  n006["如仍检测不到水箱，再次来电，安排工程师上门检查"]
  n007{"、用户不愿重新摆放水箱"}
  n008["安排工程师检查"]
  n009{"水箱中有足够的水"}
  n010["安排工程师上门检查"]
  n011{"咖啡机，确认水龙头是否打开，水龙头是否有水"}
  n012{"如果水龙头已打开或"}
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 -->|操作| n003
  n003 --> n004
  n004 --> n005
  n005 --> n006
  n006 --> n007
  n007 -->|、用户不愿重新摆放水箱| n008
  n008 --> n009
  n009 -->|水箱中有足够的水| n010
  n010 --> n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 133500000000, 17E000000AA5, 17E000000Y15, 17E000000Y29, 17E000000Y32, A12100000000, A3XK00000000, B1X800000000 | false |

## Source Trace

- Source slide: Slide 3, Slide 2, Slide 4, Slide 5
- Original extracted text: `source-ppts/extracted-text/zip-1_1_GGN_家用小电器_咖啡机_故障树_V1.1.md`
- Original generated skill: `machine-troubleshooting-skills/batch-03/coffee-machine-skill-pack-v1/skills/coffee-machine-water-tank-detection.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
