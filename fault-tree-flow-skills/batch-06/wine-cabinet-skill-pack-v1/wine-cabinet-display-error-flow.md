---
name: wine-cabinet-display-error-flow
device_type: 酒柜
issue_type: 显示异常
source_batch: batch-06
source_file: zip-new-folder/新建文件夹/4.酒柜故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "酒柜"
  - "显示异常"
  - "故障代码"
  - "E代码"
  - "E 代码"
  - "异常显示"
  - "显示"
---

# 酒柜 - 显示异常

## Trigger Keywords

- 酒柜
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
  n002{"提醒"}
  n003["如果经常出现，建议用户联系物业"]
  n004["跳转"]
  n005{"照明灯是否会亮？"}
  n006["屏幕在没有操作的情况下会进入休眠模式，不显示温度数值，是正常的一种状态，放心使用"]
  n007{"“温区”"}
  n008["“记忆”任意按键，再观察"]
  n009{"当地最近是否连续下雨？"}
  n010["应该是潮湿引起的。建议用干净的抹布擦干面板，再观察使用"]
  n011{"ACC"}
  n012["派工"]
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 -->|提醒| n003
  n003 --> n004
  n004 --> n005
  n005 --> n006
  n006 --> n007
  n007 -->|“温区”| n008
  n008 --> n009
  n009 --> n010
  n010 --> n011
  n011 -->|ACC| n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 130000000000, 13X600000000, 17E0000000LO, A12200000000, A50100000000, B2C200000000, B42000000000 | true |

## Source Trace

- Source slide: Slide 9, Slide 2, Slide 7, Slide 8
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_4.酒柜故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-06/wine-cabinet-skill-pack-v1/skills/wine-cabinet-display-error.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
