---
name: washer-dryer-water-output-flow
device_type: 洗衣机/洗干一体机
issue_type: 水路/出水问题
source_batch: batch-06
source_file: zip-new-folder/新建文件夹/5.洗衣机、洗干一体机故障树_V1.01.pptx
needs_source_confirmation: true
entry_keywords:
  - "洗衣机/洗干一体机"
  - "水路/出水问题"
  - "出水"
  - "不出水"
  - "水量"
  - "水压"
  - "进水"
  - "排水"
---

# 洗衣机/洗干一体机 - 水路/出水问题

## Trigger Keywords

- 洗衣机/洗干一体机
- 水路/出水问题
- 出水
- 不出水
- 水量
- 水压
- 进水
- 排水

## Flow

```mermaid
flowchart TD
  start["水路/出水问题"]
  n001{"烘干问题:不烘干/程序不运行"}
  n002["不工作：通电筒不转"]
  n003{"机器有没有进水？"}
  n004{"提醒"}
  n005["安排工程师上门检查"]
  n006{"羊毛洗程序"}
  n007["是根据羊毛织物的特性，为保护织物而设计的羊毛织物专用且以浸泡为主的洗涤方式，所以滚筒的运转频率很低"]
  n008{"浸泡洗程序"}
  n009["主要以浸泡为主，滚筒转动频率低，不会进行洗涤，且无排水和脱水功能"]
  n010{"1-2"}
  n011["分钟的排水阶段，建议多观察几分钟看看筒能不能转起来"]
  n012["单脱水筒不转"]
  r001["结果：dispatch"]
  start --> n001
  n001 -->|烘干问题:不烘干/程序不运行| n002
  n002 --> n003
  n003 --> n004
  n004 -->|提醒| n005
  n005 --> n006
  n006 -->|羊毛洗程序| n007
  n007 --> n008
  n008 -->|浸泡洗程序| n009
  n009 --> n010
  n010 -->|1-2| n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | A18000000000, A1X100000000, A1X1Y1000000, A28700000000, A50100000000, A50100143000, A50100X16000 | false |

## Source Trace

- Source slide: Slide 1, Slide 4, Slide 6, Slide 14
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_5.洗衣机_洗干一体机故障树_V1.01.md`
- Original generated skill: `machine-troubleshooting-skills/batch-06/washer-dryer-skill-pack-v1/skills/washer-dryer-water-output.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
