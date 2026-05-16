---
name: range-hood-07-v1-0-button-problem-flow
device_type: 吸油烟机
issue_type: 按键问题
source_batch: batch-04
source_file: zip-new-folder/新建文件夹/07-吸油烟机故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "吸油烟机"
  - "按键问题"
  - "按键"
  - "触摸"
  - "面板"
---

# 吸油烟机 - 按键问题

## Trigger Keywords

- 吸油烟机
- 按键问题
- 按键
- 触摸
- 面板

## Flow

```mermaid
flowchart TD
  start["按键问题"]
  n001{"照明灯出现了什么问题？"}
  n002{"1."}
  n003{"无法关闭"}
  n004["去当地的服务中心购买新灯泡更换后试一试，或者安排技术人员上门检查"]
  n005["安排技术人员上门检查"]
  n006{"照明灯是灯泡式的吗？（如图"}
  n007{"有几个灯出现了问题？"}
  n008{"拆灯泡方法"}
  n009{"用一字起从缝隙处将灯泡撬起即可更换"}
  n010["如果用户仍不清楚，可以建议用户在购买配件时询问中心工作人员"]
  n011{"按 照明灯按键，观察一下亮度是否有变化"}
  n012{"照明灯恢复正常"}
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 -->|1.| n003
  n003 -->|无法关闭| n004
  n004 --> n005
  n005 --> n006
  n006 --> n007
  n007 --> n008
  n008 -->|拆灯泡方法| n009
  n009 -->|用一字起从缝隙处将灯泡撬起即可更换| n010
  n010 --> n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 17E0000000E2, 17O000000000, 17O700000000, 28800000000 | true |

## Source Trace

- Source slide: Slide 9, Slide 10, Slide 12, Slide 1
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_07-吸油烟机故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-04/range-hood-07-v1-0-skill-pack-v1/skills/range-hood-07-v1-0-button-problem.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
