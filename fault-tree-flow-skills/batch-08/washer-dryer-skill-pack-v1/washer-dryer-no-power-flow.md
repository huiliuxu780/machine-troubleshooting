---
name: washer-dryer-no-power-flow
device_type: 洗衣机/洗干一体机
issue_type: 不通电
source_batch: batch-08
source_file: zip-new-folder/新建文件夹/壁挂式洗衣机故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "洗衣机/洗干一体机"
  - "不通电"
  - "没电"
  - "不显示"
---

# 洗衣机/洗干一体机 - 不通电

## Trigger Keywords

- 洗衣机/洗干一体机
- 不通电
- 没电
- 不显示

## Flow

```mermaid
flowchart TD
  start["不通电"]
  n001{"用手机充电器测试下机器电源插座是否有电呢？"}
  n002{"再按下电源按键，看一下显示屏"}
  n003{"指示灯是否亮起？"}
  n004{"插座有电"}
  n005{"插座没电"}
  n006["建议用接线板试一下，如机器通电了，那需要找物业检修墙上的电源插座。接线板只是临时用一下，不能长期使用的"]
  n007["安排工程师上门检查"]
  n008{"现在机器开始工作了吗？"}
  n009{"显示屏"}
  n010{"开始工作"}
  n011{"机器现在什么问题？转到首页"}
  n012{"无法工作"}
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 --> n003
  n003 --> n004
  n004 -->|插座有电| n005
  n005 -->|插座没电| n006
  n006 --> n007
  n007 --> n008
  n008 --> n009
  n009 -->|显示屏| n010
  n010 -->|开始工作| n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 11A200000000, 130000000000, 17E000000000, 17E000000Y31, A18000000000 | false |

## Source Trace

- Source slide: Slide 3, Slide 1, Slide 7, Slide 12
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_壁挂式洗衣机故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-08/washer-dryer-skill-pack-v1/skills/washer-dryer-no-power.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
