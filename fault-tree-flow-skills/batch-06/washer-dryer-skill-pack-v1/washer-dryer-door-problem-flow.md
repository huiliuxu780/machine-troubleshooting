---
name: washer-dryer-door-problem-flow
device_type: 洗衣机/洗干一体机
issue_type: 门问题
source_batch: batch-06
source_file: zip-new-folder/新建文件夹/5.洗衣机、洗干一体机故障树_V1.01.pptx
needs_source_confirmation: true
entry_keywords:
  - "洗衣机/洗干一体机"
  - "门问题"
  - "门打不开"
  - "门关不上"
  - "门关不严"
  - "门体"
  - "门"
---

# 洗衣机/洗干一体机 - 门问题

## Trigger Keywords

- 洗衣机/洗干一体机
- 门问题
- 门打不开
- 门关不上
- 门关不严
- 门体
- 门

## Flow

```mermaid
flowchart TD
  start["门问题"]
  n001{"烘干问题:不烘干/程序不运行"}
  n002["不工作：通电筒不转"]
  n003["安排工程师上门检查"]
  n004{"门推到位，但不工作"}
  n005["跳转：不工作：通电不工作（含不进水"]
  n006{"同时含门打不开情况，可确认是否有紧急开门，可先指导排水泵排水，再使用紧急开门"}
  n007{"WIKI"}
  n008{"部分洗衣机具有的紧急开门装置是什么，怎么使用？"}
  n009{"如果用户提及以下两种程序，解释"}
  n010{"羊毛洗程序"}
  n011["是根据羊毛织物的特性，为保护织物而设计的羊毛织物专用且以浸泡为主的洗涤方式，所以滚筒的运转频率很低"]
  n012{"浸泡洗程序"}
  r001["结果：dispatch"]
  start --> n001
  n001 -->|烘干问题:不烘干/程序不运行| n002
  n002 --> n003
  n003 --> n004
  n004 -->|门推到位，但不工作| n005
  n005 --> n006
  n006 --> n007
  n007 -->|WIKI| n008
  n008 --> n009
  n009 -->|如果用户提及以下两种程序，解释| n010
  n010 -->|羊毛洗程序| n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 160100X16000, 160100X36000, 17E000000Y31, 6902Y4000000, A18000000000, A28700000000 | true |

## Source Trace

- Source slide: Slide 1, Slide 5, Slide 6, Slide 13
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_5.洗衣机_洗干一体机故障树_V1.01.md`
- Original generated skill: `machine-troubleshooting-skills/batch-06/washer-dryer-skill-pack-v1/skills/washer-dryer-door-problem.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
