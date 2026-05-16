---
name: dishwasher-door-problem-flow
device_type: 洗碗机
issue_type: 门问题
source_batch: batch-03
source_file: zip-1/1/GGN_洗碗机产品故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "洗碗机"
  - "门问题"
  - "门打不开"
  - "门关不上"
  - "门关不严"
  - "门体"
  - "门"
---

# 洗碗机 - 门问题

## Trigger Keywords

- 洗碗机
- 门问题
- 门打不开
- 门关不上
- 门关不严
- 门体
- 门

## Flow

```mermaid
flowchart TD
  start["门问题"]
  n001{"家洗碗机门出现了什么问题？"}
  n002{"检查碗篮，洗碗粉投放盒，餐具是否有阻碍，餐具不能超出碗篮边缘。或者尝试把门打开超过"}
  n003{"秒之后再关上"}
  n004{"产品外观有显示屏吗？"}
  n005{"检查插座是否有电，插头是否插紧"}
  n006{"无电"}
  n007{"有电"}
  n008["洗碗机开门是需要稍微用一些力量的，再用力开门尝试"]
  n009{"门的白色封条掉落"}
  n010["派工"]
  n011{"中途停机"}
  n012["跳转故障树"]
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 --> n003
  n003 -->|秒之后再关上| n004
  n004 --> n005
  n005 --> n006
  n006 -->|无电| n007
  n007 -->|有电| n008
  n008 --> n009
  n009 -->|门的白色封条掉落| n010
  n010 --> n011
  n011 -->|中途停机| n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 11A200000000, 11C100000000, 11F000000000, 160100112000, 16B400XQ3000, 690100000000, 690200000000, 6902I7000000, 6902R3000000, 6902Y4000000, 6902Y5000000, 693000000000, 694200000000, 698A00000000, A50000X81000, A50100000000, A501001A0000, A501001Y7000, A50100X36000, A50100X69000, A50100X81000 | false |

## Source Trace

- Source slide: Slide 17, Slide 6, Slide 2, Slide 3
- Original extracted text: `source-ppts/extracted-text/zip-1_1_GGN_洗碗机产品故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-03/dishwasher-skill-pack-v1/skills/dishwasher-door-problem.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
