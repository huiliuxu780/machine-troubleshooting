---
name: dishwasher-button-problem-flow
device_type: 洗碗机
issue_type: 按键问题
source_batch: batch-03
source_file: zip-1/1/GGN_洗碗机产品故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "洗碗机"
  - "按键问题"
  - "按键"
  - "触摸"
  - "面板"
---

# 洗碗机 - 按键问题

## Trigger Keywords

- 洗碗机
- 按键问题
- 按键
- 触摸
- 面板

## Flow

```mermaid
flowchart TD
  start["按键问题"]
  n001{"Internal"}
  n002{"看一下机器面板上是否有油污或水渍，清洁后再重新尝试"}
  n003{"操作不灵敏"}
  n004{"无反应"}
  n005["在后期使用中要定期清洁操作面板，这样可以保证后期更好的操作机器"]
  n006{"操作面板是完全没有反应，还是操作有反应但是不灵敏"}
  n007["派工"]
  n008{"家机器操作出现了什么问题？"}
  n009{"电话解决"}
  n010{"程序无法切换"}
  n011["机器已经开始运行了。前期可能是机器门未关好导致的。后期可以继续使用，如果故障依旧出现，再联系"]
  n012["尼龙涂层），比如说刀叉等餐具将表面涂层磕碰磨损，可能会导致碗篮生锈。如果需要更换，安排工程师上门更换"]
  r001["结果：dispatch"]
  start --> n001
  n001 -->|Internal| n002
  n002 --> n003
  n003 -->|操作不灵敏| n004
  n004 -->|无反应| n005
  n005 --> n006
  n006 --> n007
  n007 --> n008
  n008 --> n009
  n009 -->|电话解决| n010
  n010 -->|程序无法切换| n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 11A200000000, 11C100000000, 11F000000000, 15002W00000, 15002X000000, 1500H8000000, 1500R4000000, 16E100000000, 16E10011C000, 6902Y5000000, 693000000000 | false |

## Source Trace

- Source slide: Slide 2, Slide 19, Slide 22, Slide 3
- Original extracted text: `source-ppts/extracted-text/zip-1_1_GGN_洗碗机产品故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-03/dishwasher-skill-pack-v1/skills/dishwasher-button-problem.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
