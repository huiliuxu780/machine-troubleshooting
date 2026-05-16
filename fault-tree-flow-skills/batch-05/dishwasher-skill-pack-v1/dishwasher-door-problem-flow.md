---
name: dishwasher-door-problem-flow
device_type: 洗碗机
issue_type: 门问题
source_batch: batch-05
source_file: zip-new-folder/新建文件夹/11-洗碗机故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "洗碗机"
  - "门问题"
  - "门打不开"
  - "门关不上"
  - "门关不严"
  - "门体"
  - "门"
---

# 洗碗机 - 门问题

## Trigger Keywords

- 洗碗机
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
  n001{"家洗碗机门出现了什么问题？"}
  n002["如果故障依旧出现，再联系"]
  n003{"稍微更用力关闭机器门后，检查机器程序是否能够正常启动？"}
  n004{"看"}
  n005{"一下洗碗机顶部有没有凸出的塑料片（儿童锁"}
  n006{"显示屏有没有显示"}
  n007{"CL"}
  n008{"？"}
  n009{"用手按压一下门板，门是否能够正常打开呢？是否有东西阻挡门打开呢？清理后再尝试开门"}
  n010{"不能"}
  n011["洗碗机开门是需要稍微用一些力量的，再用力开门尝试"]
  n012{"门的白色封条掉落"}
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 --> n003
  n003 --> n004
  n004 -->|看| n005
  n005 --> n006
  n006 --> n007
  n007 -->|CL| n008
  n008 --> n009
  n009 --> n010
  n010 -->|不能| n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 11A200000000, 11C100000000, 160100112000, 16B400XQ3000, 17E000000000, 17E000000Y42, 690100000000, 690200000000, 6902I7000000, 6902R3000000, 6902Y4000000, 6902Y5000000, 693000000000, 694200000000, 698A00000000, A50000X81000, A50100000000, A501001A0000, A501001Y7000, A50100X36000, A50100X69000, A50100X81000 | false |

## Source Trace

- Source slide: Slide 17, Slide 6, Slide 2, Slide 3
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_11-洗碗机故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-05/dishwasher-skill-pack-v1/skills/dishwasher-door-problem.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
