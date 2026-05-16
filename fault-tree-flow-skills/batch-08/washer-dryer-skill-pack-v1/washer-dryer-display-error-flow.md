---
name: washer-dryer-display-error-flow
device_type: 洗衣机/洗干一体机
issue_type: 显示异常
source_batch: batch-08
source_file: zip-new-folder/新建文件夹/壁挂式洗衣机故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "洗衣机/洗干一体机"
  - "显示异常"
  - "故障代码"
  - "E代码"
  - "E 代码"
  - "异常显示"
  - "显示"
---

# 洗衣机/洗干一体机 - 显示异常

## Trigger Keywords

- 洗衣机/洗干一体机
- 显示异常
- 故障代码
- E代码
- E 代码
- 异常显示
- 显示

## Flow

```mermaid
flowchart TD
  start["显示异常"]
  n001{"热气、白烟、焦糊味"}
  n002["不工作：通电筒不转"]
  n003{"将机器门稍微往上提一提，再往里推一下，选择棉织物（或任意程序）看一下开始图标是否闪烁"}
  n004{"看下显示屏上有没有一把钥匙图标亮起，或者"}
  n005{"代码显示"}
  n006{"秒后立马松手，会听到咔哒锁门声，再重新拉门，看门能不能被拉开？"}
  n007{"现在机器开始进水了吗？"}
  n008{"刚才有没有听见“滴滴”声或者“嗒”声？"}
  n009{"门不能被拉开"}
  n010{"不进水"}
  n011["由于机器不支持多点触控，单指操作，按住“开始”键"]
  n012{"秒，在听到嗒一声后松手（如图示"}
  r001["结果：dispatch"]
  start --> n001
  n001 -->|热气、白烟、焦糊味| n002
  n002 --> n003
  n003 --> n004
  n004 --> n005
  n005 -->|代码显示| n006
  n006 --> n007
  n007 --> n008
  n008 --> n009
  n009 -->|门不能被拉开| n010
  n010 -->|不进水| n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 130000000000, 17E000000000, 17E000000Y31, 6902Y5000000, A18000000000, A180X4000000 | false |

## Source Trace

- Source slide: Slide 1, Slide 4, Slide 7, Slide 12
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_壁挂式洗衣机故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-08/washer-dryer-skill-pack-v1/skills/washer-dryer-display-error.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
