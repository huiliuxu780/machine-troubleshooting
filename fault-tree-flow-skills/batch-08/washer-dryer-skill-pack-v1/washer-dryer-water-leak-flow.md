---
name: washer-dryer-water-leak-flow
device_type: 洗衣机/洗干一体机
issue_type: 漏水
source_batch: batch-08
source_file: zip-new-folder/新建文件夹/壁挂式洗衣机故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "洗衣机/洗干一体机"
  - "漏水"
  - "积水"
  - "冷凝水"
---

# 洗衣机/洗干一体机 - 漏水

## Trigger Keywords

- 洗衣机/洗干一体机
- 漏水
- 积水
- 冷凝水

## Flow

```mermaid
flowchart TD
  start["漏水"]
  n001{"热气、白烟、焦糊味"}
  n002["不工作：通电筒不转"]
  n003{"显示什么代码或有什么灯闪烁？"}
  n004["跳转“"]
  n005{"是刚开始工作就停止了还是工作一段时间停止的？"}
  n006{"无异常显示"}
  n007["安排工程师上门检查"]
  n008{"需要配件解决"}
  n009["建议将机器关机，重新启动再试一下"]
  n010{"筒里没水"}
  n011{"看下筒里是否有水"}
  n012{"——"}
  r001["结果：dispatch"]
  start --> n001
  n001 -->|热气、白烟、焦糊味| n002
  n002 --> n003
  n003 --> n004
  n004 --> n005
  n005 --> n006
  n006 -->|无异常显示| n007
  n007 --> n008
  n008 -->|需要配件解决| n009
  n009 --> n010
  n010 -->|筒里没水| n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 130000000000, 17E000000000, 17E000000Y31, A18000000000 | true |

## Source Trace

- Source slide: Slide 1, Slide 7, Slide 12, Slide 13
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_壁挂式洗衣机故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-08/washer-dryer-skill-pack-v1/skills/washer-dryer-water-leak.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
