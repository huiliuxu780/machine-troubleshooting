---
name: dryer-button-problem-flow
device_type: 干衣机
issue_type: 按键问题
source_batch: batch-06
source_file: zip-new-folder/新建文件夹/6.干衣机故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "干衣机"
  - "按键问题"
  - "按键"
  - "触摸"
  - "面板"
---

# 干衣机 - 按键问题

## Trigger Keywords

- 干衣机
- 按键问题
- 按键
- 触摸
- 面板

## Flow

```mermaid
flowchart TD
  start["按键问题"]
  n001{"所有按键都没反应还是个别按键？"}
  n002{"按键无法应"}
  n003{"洗衣机童锁及控制面板汇总"}
  n004["安排工程师上门检查"]
  n005["可能是按键表面有水渍，先用干抹布擦一擦，再用大拇指按一下，应该就可以正常使用了"]
  n006{"不通电"}
  n007["通电桶不转"]
  n008{"机器电源插座有电吗？"}
  n009{"贴士：用家中其它电器测试插座是否通电？"}
  n010["建议找专业的电工上门检查家的电路"]
  n011{"转一下程序旋钮，显示屏或者指示灯亮吗？"}
  n012{"Internal"}
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 -->|按键无法应| n003
  n003 -->|洗衣机童锁及控制面板汇总| n004
  n004 --> n005
  n005 --> n006
  n006 -->|不通电| n007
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
| r001 | dispatch | 111100000000, 11A200000000, 140000000000, 144000000000, 1500H8000000, 17F000000000, A1X100000000 | false |

## Source Trace

- Source slide: Slide 10, Slide 2, Slide 3, Slide 7
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_6.干衣机故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-06/dryer-skill-pack-v1/skills/dryer-button-problem.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
