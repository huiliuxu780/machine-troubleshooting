---
name: washer-dryer-accessory-flow
device_type: 洗衣机/洗干一体机
issue_type: 配件/附件
source_batch: batch-06
source_file: zip-new-folder/新建文件夹/5.洗衣机、洗干一体机故障树_V1.01.pptx
needs_source_confirmation: true
entry_keywords:
  - "洗衣机/洗干一体机"
  - "配件/附件"
  - "配件"
  - "附件"
  - "安装到位"
---

# 洗衣机/洗干一体机 - 配件/附件

## Trigger Keywords

- 洗衣机/洗干一体机
- 配件/附件
- 配件
- 附件
- 安装到位

## Flow

```mermaid
flowchart TD
  start["配件/附件"]
  n001{"烘干问题:不烘干/程序不运行"}
  n002["不工作：通电筒不转"]
  n003{"用手机充电器测试下机器电源插座是否有电呢？"}
  n004{"转动旋钮或按下电源按键，看一下显示屏"}
  n005{"指示灯是否亮起？"}
  n006{"提醒"}
  n007{"插座没电"}
  n008["建议用接线板试一下，如机器通电了，那需要找物业检修墙上的电源插座。接线板只是临时用一下，不能长期使用的"]
  n009["安排工程师上门检查"]
  n010{"现在机器开始工作了吗？"}
  n011{"显示屏"}
  n012{"开始工作"}
  r001["结果：dispatch"]
  start --> n001
  n001 -->|烘干问题:不烘干/程序不运行| n002
  n002 --> n003
  n003 --> n004
  n004 --> n005
  n005 --> n006
  n006 -->|提醒| n007
  n007 -->|插座没电| n008
  n008 --> n009
  n009 --> n010
  n010 --> n011
  n011 -->|显示屏| n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 11A200000000, 160100X16000, A1X100000000, A1X1Y1000000 | false |

## Source Trace

- Source slide: Slide 1, Slide 2, Slide 4, Slide 5
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_5.洗衣机_洗干一体机故障树_V1.01.md`
- Original generated skill: `machine-troubleshooting-skills/batch-06/washer-dryer-skill-pack-v1/skills/washer-dryer-accessory.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
