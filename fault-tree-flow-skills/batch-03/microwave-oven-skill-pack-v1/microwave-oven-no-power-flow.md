---
name: microwave-oven-no-power-flow
device_type: 微波烤箱
issue_type: 不通电
source_batch: batch-03
source_file: zip-1/1/GGN_微波烤箱(炉)故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "微波烤箱"
  - "不通电"
  - "没电"
  - "不显示"
---

# 微波烤箱 - 不通电

## Trigger Keywords

- 微波烤箱
- 不通电
- 没电
- 不显示

## Flow

```mermaid
flowchart TD
  start["不通电"]
  n001{"有程序显示"}
  n002["之前只是关闭了显示，建议观察使用，有需要再联系"]
  n003{"按电源按键或旋转旋钮，产品是否有显示？"}
  n004["跳转“"]
  n005{"机器门打开后，照明灯亮不亮？"}
  n006["安排技术人员上门检查"]
  n007{"不显示"}
  n008["如果有显示不工作，跳转至"]
  n009["安排工程师上门检查"]
  n010["建议联系专业电工检查家里电路"]
  n011{"检查家中其它电源插座是否有电？"}
  n012{"用别的小电器插在微波炉的插座上，看是否有电"}
  r001["结果：dispatch"]
  start --> n001
  n001 -->|有程序显示| n002
  n002 --> n003
  n003 --> n004
  n004 --> n005
  n005 --> n006
  n006 --> n007
  n007 -->|不显示| n008
  n008 --> n009
  n009 --> n010
  n010 --> n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 11A200000000, 131500000320 | false |

## Source Trace

- Source slide: Slide 4, Slide 2, Slide 3
- Original extracted text: `source-ppts/extracted-text/zip-1_1_GGN_微波烤箱_炉_故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-03/microwave-oven-skill-pack-v1/skills/microwave-oven-no-power.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
