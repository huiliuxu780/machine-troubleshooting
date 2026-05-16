---
name: wine-cabinet-button-problem-flow
device_type: 酒柜
issue_type: 按键问题
source_batch: batch-06
source_file: zip-new-folder/新建文件夹/4.酒柜故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "酒柜"
  - "按键问题"
  - "按键"
  - "触摸"
  - "面板"
---

# 酒柜 - 按键问题

## Trigger Keywords

- 酒柜
- 按键问题
- 按键
- 触摸
- 面板

## Flow

```mermaid
flowchart TD
  start["按键问题"]
  n001{"酒柜的显示屏亮吗？"}
  n002{"、显示屏不亮"}
  n003{"、无显示屏"}
  n004{"按一下酒柜上的总电源开关（如图），观察照明灯是否会亮？"}
  n005{"照明灯亮"}
  n006["可能是不小心关闭了电源开关，建议再观察使用"]
  n007{"有检查电源插座有电吗？可以用手机充电器或吹风试一下"}
  n008{"插座有电"}
  n009{"没有电"}
  n010["建议找专业"]
  n011{"显示屏亮"}
  n012["再按一下照明灯开关（如照明开关在门框上方的可以来回拨动一下"]
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 -->|、显示屏不亮| n003
  n003 -->|、无显示屏| n004
  n004 --> n005
  n005 -->|照明灯亮| n006
  n006 --> n007
  n007 --> n008
  n008 -->|插座有电| n009
  n009 -->|没有电| n010
  n010 --> n011
  n011 -->|显示屏亮| n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 160100X51000, 160100X84000, 17O700000000, A12200000000, A50100000000, B2C200000000, B42000000000 | false |

## Source Trace

- Source slide: Slide 11, Slide 2, Slide 7, Slide 8
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_4.酒柜故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-06/wine-cabinet-skill-pack-v1/skills/wine-cabinet-button-problem.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
