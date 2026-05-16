---
name: range-hood-07-v1-0-display-error-flow
device_type: 吸油烟机
issue_type: 显示异常
source_batch: batch-04
source_file: zip-new-folder/新建文件夹/07-吸油烟机故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "吸油烟机"
  - "显示异常"
  - "故障代码"
  - "E代码"
  - "E 代码"
  - "异常显示"
  - "显示"
---

# 吸油烟机 - 显示异常

## Trigger Keywords

- 吸油烟机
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
  n001{"机器上显示了什么？"}
  n002{"显示异常"}
  n003{"显示童锁图标"}
  n004["这不是故障，机器正在运行子清洁程序，建议程序结束之后再使用机器"]
  n005{"这个图标在闪烁还是一直显示？"}
  n006["这不是故障，是自清洁提醒，按一下自清洁按键，机器上会出现运行时间，程序结束后，显示会消失"]
  n007["这不是故障，是提醒需要清洗滤芯了，直接在微信公众号官方商城或天猫服务旗舰店中购买清洗服务，会有工程师上门服务"]
  n008{"E3"}
  n009["安排技术人员上门检查"]
  n010{"有声音的信号问题"}
  n011["跳转到“显示"]
  n012{"滤网有积油"}
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 -->|显示异常| n003
  n003 -->|显示童锁图标| n004
  n004 --> n005
  n005 --> n006
  n006 --> n007
  n007 --> n008
  n008 -->|E3| n009
  n009 --> n010
  n010 -->|有声音的信号问题| n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 130000000000, 140000000000, 17E0000000E2, 17E0000000E3, 30300000000, B30300000000 | true |

## Source Trace

- Source slide: Slide 15, Slide 1, Slide 2, Slide 3
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_07-吸油烟机故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-04/range-hood-07-v1-0-skill-pack-v1/skills/range-hood-07-v1-0-display-error.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
