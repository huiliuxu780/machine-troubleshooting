---
name: washer-dryer-noise-flow
device_type: 洗衣机/洗干一体机
issue_type: 声音问题
source_batch: batch-06
source_file: zip-new-folder/新建文件夹/5.洗衣机、洗干一体机故障树_V1.01.pptx
needs_source_confirmation: true
entry_keywords:
  - "洗衣机/洗干一体机"
  - "声音问题"
  - "声音"
  - "噪音"
  - "异响"
  - "振动"
---

# 洗衣机/洗干一体机 - 声音问题

## Trigger Keywords

- 洗衣机/洗干一体机
- 声音问题
- 声音
- 噪音
- 异响
- 振动

## Flow

```mermaid
flowchart TD
  start["声音问题"]
  n001{"烘干问题:不烘干/程序不运行"}
  n002["不工作：通电筒不转"]
  n003{"是新机第一次使用还是用了一段时间？"}
  n004{"在停机状态下，检查内筒是否有异物，同时用手转动内筒，听一听是否有异响？"}
  n005["安排工程师上门检查"]
  n006{"门推到位"}
  n007["的洗衣机采用排水泵向外抽水，工作时会有呼哧声；脱水时转速较高，电机也会发出啸叫声，所以感觉声音大一些。建议观察使用"]
  n008{"空筒有异响"}
  n009["提示：所有用户不愿意清理排水泵，希望直接上门的情形，均提醒：清理排水泵比较简单，如果安排上门，不仅需要等在家里，还会涉及费用，…"]
  n010["因为排水泵密封性比较强，可能比较难拧开，逆时针稍微用些力再试一下，或者家人帮忙试一下"]
  n011["清理排水泵比较简单，如果安排上门，不仅需要等在家里，还会涉及费用，所以建议先清理试试"]
  n012{"确认排水泵有无异物"}
  r001["结果：dispatch"]
  start --> n001
  n001 -->|烘干问题:不烘干/程序不运行| n002
  n002 --> n003
  n003 --> n004
  n004 --> n005
  n005 --> n006
  n006 -->|门推到位| n007
  n007 --> n008
  n008 -->|空筒有异响| n009
  n009 --> n010
  n010 --> n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 130000000000, 140000000000, 17E000000000, 17E000000Y31, A1B000000000, A23200000000 | true |

## Source Trace

- Source slide: Slide 1, Slide 7, Slide 9, Slide 11
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_5.洗衣机_洗干一体机故障树_V1.01.md`
- Original generated skill: `machine-troubleshooting-skills/batch-06/washer-dryer-skill-pack-v1/skills/washer-dryer-noise.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
