---
name: planter-plant-abnormal-flow
device_type: 种植机
issue_type: 植物异常或死亡
source_batch: batch-09
source_file: zip-new-folder/新建文件夹/种植机V_1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "种植机"
  - "植物异常或死亡"
  - "植物异常"
  - "死亡"
  - "枯萎"
  - "生虫"
  - "绿藻"
  - "倒伏"
---

# 种植机 - 植物异常或死亡

## Trigger Keywords

- 种植机
- 植物异常或死亡
- 植物异常
- 死亡
- 枯萎
- 生虫
- 绿藻
- 倒伏

## Flow

```mermaid
flowchart TD
  start["植物异常或死亡"]
  n001{"植物生长中具体出现了什么问题呢？"}
  n002{"短信推送"}
  n003{"是否使用了假期模式？"}
  n004["建议用酒精兑水至"]
  n005{"喷洒杀虫或驱虫"}
  n006["建议调回到正常模式后再观察"]
  n007{"可能是生长环境温度太低"}
  n008["太低，建议将机器转移到温暖的环境下（通常室温控制在"]
  n009{"及时补充水和营养液"}
  n010["收割后部分根自动腐烂脱落，这是植物自我修复调整的过程。放心"]
  n011{"太阴暗潮湿"}
  n012["建议将机器转移"]
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 -->|短信推送| n003
  n003 --> n004
  n004 --> n005
  n005 -->|喷洒杀虫或驱虫| n006
  n006 --> n007
  n007 -->|可能是生长环境温度太低| n008
  n008 --> n009
  n009 -->|及时补充水和营养液| n010
  n010 --> n011
  n011 -->|太阴暗潮湿| n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 17X000000000 | true |

## Source Trace

- Source slide: Slide 5, Slide 2
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_种植机V_1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-09/planter-skill-pack-v1/skills/planter-plant-abnormal.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
