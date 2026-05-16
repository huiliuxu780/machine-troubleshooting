---
name: microwave-oven-noise-flow
device_type: 微波炉
issue_type: 声音问题
source_batch: batch-05
source_file: zip-new-folder/新建文件夹/15-微波炉故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "微波炉"
  - "声音问题"
  - "声音"
  - "噪音"
  - "异响"
  - "振动"
---

# 微波炉 - 声音问题

## Trigger Keywords

- 微波炉
- 声音问题
- 声音
- 噪音
- 异响
- 振动

## Flow

```mermaid
flowchart TD
  start["声音问题"]
  n001{"机器工作的时候有嗡嗡声、噼啪声还是有其他的声音？"}
  n002["安排技术人员上门检查"]
  n003{"是否使用了金属餐具进行加热？"}
  n004["建议观察使用，有需要再联系"]
  n005["金边餐具在机器中容易引起打火，使用玻璃或者陶瓷"]
  n006{"等微波炉专用餐具"}
  n007["金属餐具在机器中容易引起打火，使用玻璃或者陶瓷"]
  n008{"声音问题"}
  n009["圆盘不转动"]
  n010{"不方便确认插座是否有电"}
  n011["联系物业或电工进行电路检查"]
  n012{"用别的小电器插在微波炉的插座上，看是否有电"}
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 --> n003
  n003 --> n004
  n004 --> n005
  n005 --> n006
  n006 -->|等微波炉专用餐具| n007
  n007 --> n008
  n008 -->|声音问题| n009
  n009 --> n010
  n010 --> n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 11A200000000, 1400H1000000 | false |

## Source Trace

- Source slide: Slide 10, Slide 1, Slide 2, Slide 3
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_15-微波炉故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-05/microwave-oven-skill-pack-v1/skills/microwave-oven-noise.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
