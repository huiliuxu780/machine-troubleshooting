---
name: washer-dryer-door-problem-flow
device_type: 洗衣机/洗干一体机
issue_type: 门问题
source_batch: batch-08
source_file: zip-new-folder/新建文件夹/壁挂式洗衣机故障树_V1.0.pptx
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
  n001{"热气、白烟、焦糊味"}
  n002["不工作：通电筒不转"]
  n003["安排工程师上门检查"]
  n004{"门推到位，但不工作"}
  n005["跳转：不工作：通电不工作（含不进水"]
  n006{"是程序结束后门打不开，还是中途想打开门？"}
  n007{"程序结束后"}
  n008{"显示屏上有钥匙符号吗？"}
  n009["这是机器开启了儿童锁功能，提供机器型号，我指导取消就可以了"]
  n010{"显示童锁符号"}
  n011["机器有安全保护功能，当机器内部水位、温度、转数较高时无法开门"]
  n012["建议等程序结"]
  r001["结果：dispatch"]
  start --> n001
  n001 -->|热气、白烟、焦糊味| n002
  n002 --> n003
  n003 --> n004
  n004 -->|门推到位，但不工作| n005
  n005 --> n006
  n006 --> n007
  n007 -->|程序结束后| n008
  n008 --> n009
  n009 --> n010
  n010 -->|显示童锁符号| n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 11A200000000, 160100X16000, 17E000000Y31, 6902Y4000000 | false |

## Source Trace

- Source slide: Slide 1, Slide 6, Slide 14, Slide 3
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_壁挂式洗衣机故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-08/washer-dryer-skill-pack-v1/skills/washer-dryer-door-problem.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
