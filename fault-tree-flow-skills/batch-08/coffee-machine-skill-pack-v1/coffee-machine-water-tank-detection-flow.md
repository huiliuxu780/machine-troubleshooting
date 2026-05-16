---
name: coffee-machine-water-tank-detection-flow
device_type: 咖啡机
issue_type: 检测不到水箱/水
source_batch: batch-08
source_file: zip-new-folder/新建文件夹/咖啡机 V_1.0.pptx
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
  n001{"看一下"}
  n002{"咖啡豆箱中"}
  n003{"有没有咖啡豆"}
  n004{"？"}
  n005{"没有咖啡豆"}
  n006{""}
  n007["安排工程师上门"]
  n008{"检查"}
  n009["可能是咖啡豆含油量高，导致检测不到咖啡豆。建议更换低油的咖啡豆或者手动搅拌一下咖啡豆，再重新尝试打咖啡"]
  n010["这表示需要添加咖啡豆，添加咖啡豆后再观察使用"]
  n011{"水箱中是否有足够的水？"}
  n012{"操作"}
  r001["结果：unknown"]
  start --> n001
  n001 --> n002
  n002 -->|咖啡豆箱中| n003
  n003 --> n004
  n004 --> n005
  n005 -->|没有咖啡豆| n006
  n006 -->|| n007
  n007 --> n008
  n008 -->|检查| n009
  n009 --> n010
  n010 --> n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | unknown | 133500000000, 17E000000AA5, 17E000000Y15, A3XK00000000 | false |

## Source Trace

- Source slide: Slide 1, Slide 2, Slide 3, Slide 4
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_咖啡机_V_1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-08/coffee-machine-skill-pack-v1/skills/coffee-machine-water-tank-detection.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
