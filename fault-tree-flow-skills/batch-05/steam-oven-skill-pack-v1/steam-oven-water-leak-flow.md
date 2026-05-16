---
name: steam-oven-water-leak-flow
device_type: 蒸箱
issue_type: 漏水
source_batch: batch-05
source_file: zip-new-folder/新建文件夹/09-蒸箱故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "蒸箱"
  - "漏水"
  - "积水"
  - "冷凝水"
---

# 蒸箱 - 漏水

## Trigger Keywords

- 蒸箱
- 漏水
- 积水
- 冷凝水

## Flow

```mermaid
flowchart TD
  start["漏水"]
  n001{""}
  n002{"显示屏或机器操作面板上显示什么内容？"}
  n003["可能是长时间按住按键或按键被卡住，建议断电后重新通电"]
  n004["机器需要设置北京时间后才能工作。建议设置后再观察"]
  n005{"提醒除垢或除垢未完"}
  n006["成，机器无法工作。建议"]
  n007{"水快、蒸制时进水不止"}
  n008["跳转到“显示"]
  n009{"机器哪个部位有水？"}
  n010{"底部的圆盘内（蒸发皿内"}
  n011["烹饪结束后，内腔底部的圆盘内（蒸发皿）有水是正常的，建议每次使用后用海绵吸干，以免下次使用时有可能出现溢水的情况"]
  n012{"水箱加满后使用了多长时间？（也可以询问运行多久就提示缺水"}
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 --> n003
  n003 --> n004
  n004 --> n005
  n005 -->|提醒除垢或除垢未完| n006
  n006 --> n007
  n007 -->|水快、蒸制时进水不止| n008
  n008 --> n009
  n009 --> n010
  n010 -->|底部的圆盘内（蒸发皿内| n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 11A200000000, 130000000000, 1500Q4000000, 17E000000000, 17E00000000C, 17E0000000F8, 17E000000E11, 17E000000Y06, 17E000000Y29, 17E000000Y39, A12200000000, A50100000000, A50100163000 | true |

## Source Trace

- Source slide: Slide 4, Slide 8, Slide 2, Slide 3
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_09-蒸箱故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-05/steam-oven-skill-pack-v1/skills/steam-oven-water-leak.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
