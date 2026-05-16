---
name: dryer-door-problem-flow
device_type: 干衣机
issue_type: 门问题
source_batch: batch-06
source_file: zip-new-folder/新建文件夹/6.干衣机故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "干衣机"
  - "门问题"
  - "门打不开"
  - "门关不上"
  - "门关不严"
  - "门体"
  - "门"
---

# 干衣机 - 门问题

## Trigger Keywords

- 干衣机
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
  n001{"不通电"}
  n002["通电桶不转"]
  n003{"机器电源插座有电吗？"}
  n004{"贴士：用家中其它电器测试插座是否通电？"}
  n005["建议找专业的电工上门检查家的电路"]
  n006{"转一下程序旋钮，显示屏或者指示灯亮吗？"}
  n007["安排工程师上门检查"]
  n008{"Internal"}
  n009{"是一开始桶不转，还是工作到一半桶不转？"}
  n010{"诊断代码"}
  n011{"把机门往里推到位，按一下开始键看机器内桶能转吗？"}
  n012{"机器有电吗？显示屏有没有异常显示？"}
  r001["结果：dispatch"]
  start --> n001
  n001 -->|不通电| n002
  n002 --> n003
  n003 --> n004
  n004 --> n005
  n005 --> n006
  n006 --> n007
  n007 --> n008
  n008 -->|Internal| n009
  n009 --> n010
  n010 -->|诊断代码| n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 11A200000000, A1X100000000, A23100000000, A28300000000 | false |

## Source Trace

- Source slide: Slide 2, Slide 3, Slide 4, Slide 5
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_6.干衣机故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-06/dryer-skill-pack-v1/skills/dryer-door-problem.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
