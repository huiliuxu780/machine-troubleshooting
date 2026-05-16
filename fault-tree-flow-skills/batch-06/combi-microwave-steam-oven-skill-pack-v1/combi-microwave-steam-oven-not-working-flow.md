---
name: combi-microwave-steam-oven-not-working-flow
device_type: 微蒸烤三合一
issue_type: 不工作
source_batch: batch-06
source_file: zip-new-folder/新建文件夹/16-微蒸烤（三合一）故障树_V_1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "微蒸烤三合一"
  - "不工作"
  - "不启动"
  - "通电不工作"
---

# 微蒸烤三合一 - 不工作

## Trigger Keywords

- 微蒸烤三合一
- 不工作
- 不启动
- 通电不工作

## Flow

```mermaid
flowchart TD
  start["不工作"]
  n001{"不加热"}
  n002["跳转至显示代码"]
  n003{"显示屏有没有显示"}
  n004{"00:40"}
  n005{"？"}
  n006{"看一下显示屏有没有显示故障代码或图标？"}
  n007{"Internal"}
  n008{"选择大面积烧烤，内部加热管（红色）亮不亮？"}
  n009{"微波不工作"}
  n010{"操作方法正确"}
  n011["安排工程师上门检查"]
  n012["建议将水箱取出重新摆放试一下"]
  r001["结果：dispatch"]
  start --> n001
  n001 -->|不加热| n002
  n002 --> n003
  n003 --> n004
  n004 -->|00:40| n005
  n005 --> n006
  n006 --> n007
  n007 -->|Internal| n008
  n008 --> n009
  n009 -->|微波不工作| n010
  n010 -->|操作方法正确| n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 13X600000000, 160100XE9000, 17E000000ZZ8, 17F000000000, A30A00000000, A30CN4000000, C11000000370, C11100000000 | true |

## Source Trace

- Source slide: Slide 3, Slide 5, Slide 6, Slide 7
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_16-微蒸烤_三合一_故障树_V_1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-06/combi-microwave-steam-oven-skill-pack-v1/skills/combi-microwave-steam-oven-not-working.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
