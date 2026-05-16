---
name: washer-dryer-noise-flow
device_type: 洗衣机/洗干一体机
issue_type: 声音问题
source_batch: batch-08
source_file: zip-new-folder/新建文件夹/壁挂式洗衣机故障树_V1.0.pptx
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
  n001{"热气、白烟、焦糊味"}
  n002["不工作：通电筒不转"]
  n003{"是新机第一次使用还是用了一段时间？"}
  n004{"在停机状态下，检查内筒是否有异物，同时用手转动内筒，听一听是否有异响？"}
  n005{"已使用一段时间"}
  n006{"、洗衣机在高速脱水的时候是否有很明显的晃动；"}
  n007{"、检查一下进水管是否紧贴柜板或者墙壁（进水管由于水锤作用会抖动，可能发出敲打墙壁或柜子的声音"}
  n008{"ACC"}
  n009["派工"]
  n010{"晃动严重"}
  n011["建议使用泡沫胶带或者海绵将柜板（墙面）与进水管隔开，以减轻或消除这种声音"]
  n012{"有什么代码显示或有什么灯在闪烁？"}
  r001["结果：dispatch"]
  start --> n001
  n001 -->|热气、白烟、焦糊味| n002
  n002 --> n003
  n003 --> n004
  n004 --> n005
  n005 -->|已使用一段时间| n006
  n006 --> n007
  n007 --> n008
  n008 -->|ACC| n009
  n009 --> n010
  n010 -->|晃动严重| n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 130000000000, 140000000000, 17E000000000, 17E000000Y31, A18000000000 | false |

## Source Trace

- Source slide: Slide 1, Slide 8, Slide 12, Slide 7
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_壁挂式洗衣机故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-08/washer-dryer-skill-pack-v1/skills/washer-dryer-noise.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
