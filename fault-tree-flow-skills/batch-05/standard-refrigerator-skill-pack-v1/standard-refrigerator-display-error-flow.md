---
name: standard-refrigerator-display-error-flow
device_type: 普通冰箱
issue_type: 显示异常
source_batch: batch-05
source_file: zip-new-folder/新建文件夹/1.普通冰箱故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "普通冰箱"
  - "显示异常"
  - "故障代码"
  - "E代码"
  - "E 代码"
  - "异常显示"
  - "显示"
---

# 普通冰箱 - 显示异常

## Trigger Keywords

- 普通冰箱
- 显示异常
- 故障代码
- E代码
- E 代码
- 异常显示
- 显示

## Flow

```mermaid
flowchart TD
  start["显示异常"]
  n001{"冰箱的显示屏上显示什么？"}
  n002{"14"}
  n003{"提醒"}
  n004["如果经常出现，建议用户联系物业"]
  n005["跳转"]
  n006{"照明灯是否会亮？"}
  n007["屏幕在没有操作的情况下会进入休眠模式，不显示温度数值，是正常的一种状态，放心使用"]
  n008{"“温区”"}
  n009["“记忆”任意按键，再观察"]
  n010{"当地最近是否连续下雨？"}
  n011["应该是潮湿引起的。建议用干净的抹布擦干面板，再观察使用"]
  n012{"ACC"}
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 -->|14| n003
  n003 -->|提醒| n004
  n004 --> n005
  n005 --> n006
  n006 --> n007
  n007 --> n008
  n008 -->|“温区”| n009
  n009 --> n010
  n010 --> n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 11A200000000, 130000000000, 13X600000000, 160100X01000, 17E000000000, 17E0000000LO, 17F000000000 | true |

## Source Trace

- Source slide: Slide 13, Slide 14, Slide 15, Slide 2
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_1.普通冰箱故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-05/standard-refrigerator-skill-pack-v1/skills/standard-refrigerator-display-error.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
