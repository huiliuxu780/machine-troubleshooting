---
name: disinfection-cabinet-door-problem-flow
device_type: 消毒柜
issue_type: 门问题
source_batch: batch-09
source_file: zip-new-folder/新建文件夹/消毒柜故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "消毒柜"
  - "门问题"
  - "门打不开"
  - "门关不上"
  - "门关不严"
  - "门体"
  - "门"
---

# 消毒柜 - 门问题

## Trigger Keywords

- 消毒柜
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
  n001{"机器开始工作了吗？"}
  n002{"用户接受解释"}
  n003{"门打不开"}
  n004["机器在工作的时候门是打不开的，建议等程序结束后再开门"]
  n005{"坚持要提前开门"}
  n006["安排工程师上门检查"]
  n007["机器是正常的，建议"]
  n008["观察使用"]
  n009["触摸"]
  n010{"坚持要立即开门"}
  n011["建议"]
  n012["这是非常规的操作方法，除非在很紧急的情况下，否则不建议使用"]
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 -->|用户接受解释| n003
  n003 -->|门打不开| n004
  n004 --> n005
  n005 -->|坚持要提前开门| n006
  n006 --> n007
  n007 --> n008
  n008 --> n009
  n009 --> n010
  n010 -->|坚持要立即开门| n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 160100X10000, 160100X36000 | false |

## Source Trace

- Source slide: Slide 2, Slide 12, Slide 3, Slide 4
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_消毒柜故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-09/disinfection-cabinet-skill-pack-v1/skills/disinfection-cabinet-door-problem.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
