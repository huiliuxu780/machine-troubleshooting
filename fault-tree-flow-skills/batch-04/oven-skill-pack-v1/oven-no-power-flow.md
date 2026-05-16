---
name: oven-no-power-flow
device_type: 烤箱
issue_type: 不通电
source_batch: batch-04
source_file: zip-1/1/GGN_烤箱产品故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "烤箱"
  - "不通电"
  - "没电"
  - "不显示"
---

# 烤箱 - 不通电

## Trigger Keywords

- 烤箱
- 不通电
- 没电
- 不显示

## Flow

```mermaid
flowchart TD
  start["不通电"]
  n001{"选择程序后显示屏有显示吗？"}
  n002{"检查家中其它电源插座是否有电？"}
  n003["联系专业电工检查家里电路"]
  n004["机器是正常的，建议再观察使用"]
  n005{"如用户询问为什么不显示北京时间？解释：可能是开启了时钟隐藏功能。（待机状态下，部分烤箱的时钟是可以被隐藏的，可以参考说明书基础…"}
  n006{"烤箱电源可用/无启动功能"}
  n007["派工"]
  n008{"使用加热功能跳闸吗？"}
  n009{"建议联系物业检查家里的电路是否正常"}
  n010{"ACC"}
  n011{"演示模式？"}
  n012{"取消延时结束功能即可工作"}
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 --> n003
  n003 --> n004
  n004 --> n005
  n005 --> n006
  n006 -->|烤箱电源可用/无启动功能| n007
  n007 --> n008
  n008 --> n009
  n009 --> n010
  n010 -->|ACC| n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 11C100000000, 11C1000001XZ, 11C1001713X3, A11000000000, C14000X99000, C1X300000000 | false |

## Source Trace

- Source slide: Slide 4, Slide 2, Slide 3, Slide 5
- Original extracted text: `source-ppts/extracted-text/zip-1_1_GGN_烤箱产品故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-04/oven-skill-pack-v1/skills/oven-no-power.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
