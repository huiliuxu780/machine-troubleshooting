---
name: microwave-oven-grill-abnormal-flow
device_type: 微波炉
issue_type: 烧烤功能异常
source_batch: batch-05
source_file: zip-new-folder/新建文件夹/15-微波炉故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "微波炉"
  - "烧烤功能异常"
  - "烧烤"
  - "烤熟"
  - "焦糊"
---

# 微波炉 - 烧烤功能异常

## Trigger Keywords

- 微波炉
- 烧烤功能异常
- 烧烤
- 烤熟
- 焦糊

## Flow

```mermaid
flowchart TD
  start["烧烤功能异常"]
  n001{"声音问题"}
  n002["圆盘不转动"]
  n003{"用户不方便更改程序"}
  n004["可能是烧烤时间不够或烧烤模式选择不合适，建议参考说明书中的菜谱，重新试一试"]
  n005["建议观察使用，有需要再联系"]
  n006["跳转“"]
  n007["可能是烧烤时间较长或烧烤模式选择不合适，建议参考说明书中的菜谱，重新试一试"]
  n008{"不方便确认插座是否有电"}
  n009["安排技术人员上门检查"]
  n010["联系物业或电工进行电路检查"]
  n011{"用别的小电器插在微波炉的插座上，看是否有电"}
  n012["圆盘转不动"]
  r001["结果：dispatch"]
  start --> n001
  n001 -->|声音问题| n002
  n002 --> n003
  n003 -->|用户不方便更改程序| n004
  n004 --> n005
  n005 --> n006
  n006 --> n007
  n007 --> n008
  n008 --> n009
  n009 --> n010
  n010 --> n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, C28100000000, C31000000330 | false |

## Source Trace

- Source slide: Slide 1, Slide 12, Slide 13, Slide 2
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_15-微波炉故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-05/microwave-oven-skill-pack-v1/skills/microwave-oven-grill-abnormal.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
