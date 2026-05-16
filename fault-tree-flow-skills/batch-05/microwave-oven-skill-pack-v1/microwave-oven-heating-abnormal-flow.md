---
name: microwave-oven-heating-abnormal-flow
device_type: 微波炉
issue_type: 加热异常
source_batch: batch-05
source_file: zip-new-folder/新建文件夹/15-微波炉故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "微波炉"
  - "加热异常"
  - "不加热"
  - "加热慢"
  - "加热过度"
  - "加热不均"
---

# 微波炉 - 加热异常

## Trigger Keywords

- 微波炉
- 加热异常
- 不加热
- 加热慢
- 加热过度
- 加热不均

## Flow

```mermaid
flowchart TD
  start["加热异常"]
  n001{"声音问题"}
  n002["圆盘不转动"]
  n003{"机器门打开后，照明灯亮不亮？"}
  n004{"是否使用了金属餐具进行加热？"}
  n005["安排技术人员上门检查"]
  n006["金属餐具微波是穿透不了的，使用玻璃或者陶瓷餐具进行加热"]
  n007["跳转“"]
  n008{"加热异常"}
  n009["建议观察使用，有需要联系"]
  n010{"用户不方便更改程序"}
  n011["可能是加热时间不够或功率太小，建议选择时间长一点或大功率的模式进行加热"]
  n012{"加热不足"}
  r001["结果：dispatch"]
  start --> n001
  n001 -->|声音问题| n002
  n002 --> n003
  n003 --> n004
  n004 --> n005
  n005 --> n006
  n006 --> n007
  n007 --> n008
  n008 -->|加热异常| n009
  n009 --> n010
  n010 -->|用户不方便更改程序| n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 11100000000, 27000000330, 28100000000 | false |

## Source Trace

- Source slide: Slide 1, Slide 6, Slide 7, Slide 8
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_15-微波炉故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-05/microwave-oven-skill-pack-v1/skills/microwave-oven-heating-abnormal.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
