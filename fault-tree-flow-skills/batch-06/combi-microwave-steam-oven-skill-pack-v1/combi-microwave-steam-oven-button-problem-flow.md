---
name: combi-microwave-steam-oven-button-problem-flow
device_type: 微蒸烤三合一
issue_type: 按键问题
source_batch: batch-06
source_file: zip-new-folder/新建文件夹/16-微蒸烤（三合一）故障树_V_1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "微蒸烤三合一"
  - "按键问题"
  - "按键"
  - "触摸"
  - "面板"
---

# 微蒸烤三合一 - 按键问题

## Trigger Keywords

- 微蒸烤三合一
- 按键问题
- 按键
- 触摸
- 面板

## Flow

```mermaid
flowchart TD
  start["按键问题"]
  n001{"按键完全没反应还是部分没反应？"}
  n002{"通电"}
  n003{"显示屏有没有显示童锁？"}
  n004["可能是按键表面有油污或水渍，建议擦干净后再观察使用"]
  n005{"部分没反应"}
  n006["可能是静电导致的，花屏会自动消失，这是正常的。建议清洁的时候用棉布，不能用化纤的"]
  n007["安排工程师上门检查"]
  n008{"触摸童锁键"}
  n009["秒，解锁后再观察使用"]
  n010{"机器"}
  n011{"操作面板上显示什么内容？"}
  n012["可能是面板按键有污渍，建议断电清洁后再观察使用"]
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 -->|通电| n003
  n003 --> n004
  n004 --> n005
  n005 -->|部分没反应| n006
  n006 --> n007
  n007 --> n008
  n008 -->|触摸童锁键| n009
  n009 --> n010
  n010 --> n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 130000000000, 13X600000000, 17E000000AG9, 17E000000X13, 17E000000X37, 17F000000000, A30CN4000000, C11000000370, C11100000000 | true |

## Source Trace

- Source slide: Slide 7, Slide 11, Slide 2, Slide 3
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_16-微蒸烤_三合一_故障树_V_1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-06/combi-microwave-steam-oven-skill-pack-v1/skills/combi-microwave-steam-oven-button-problem.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
