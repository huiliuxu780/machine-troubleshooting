---
name: steam-oven-no-power-flow
device_type: 蒸箱
issue_type: 不通电
source_batch: batch-08
source_file: zip-new-folder/新建文件夹/抽屉蒸箱_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "蒸箱"
  - "不通电"
  - "没电"
  - "不显示"
---

# 蒸箱 - 不通电

## Trigger Keywords

- 蒸箱
- 不通电
- 没电
- 不显示

## Flow

```mermaid
flowchart TD
  start["不通电"]
  n001{"不通电"}
  n002["机器是正常的，建议再观察使用"]
  n003{"如用户询问为什么不显示北京时间？解释：可能是开启了时钟隐藏功能。（待机状态下，部分蒸汽炉的时钟是可以被隐藏的，参考说明书基础设…"}
  n004{"检查家中其它电源插座是否有电？"}
  n005["联系电工或物业检查电路后，再试一下机器"]
  n006["安排工程师上门检查"]
  n007{"按下电源开关，选择程序后是否有 显示？"}
  n008{"无显示"}
  n009{"不显示"}
  n010["联系专业电工检查家里电路"]
  n011{"检查抽屉是否全部拉出"}
  n012["将抽屉拉到位"]
  r001["结果：dispatch"]
  start --> n001
  n001 -->|不通电| n002
  n002 --> n003
  n003 --> n004
  n004 --> n005
  n005 --> n006
  n006 --> n007
  n007 --> n008
  n008 -->|无显示| n009
  n009 -->|不显示| n010
  n010 --> n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 131500000320 | true |

## Source Trace

- Source slide: Slide 2, Slide 9
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_抽屉蒸箱_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-08/steam-oven-skill-pack-v1/skills/steam-oven-no-power.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
