---
name: standard-refrigerator-accessory-flow
device_type: 普通冰箱
issue_type: 配件/附件
source_batch: batch-05
source_file: zip-new-folder/新建文件夹/1.普通冰箱故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "普通冰箱"
  - "配件/附件"
  - "配件"
  - "附件"
  - "安装到位"
---

# 普通冰箱 - 配件/附件

## Trigger Keywords

- 普通冰箱
- 配件/附件
- 配件
- 附件
- 安装到位

## Flow

```mermaid
flowchart TD
  start["配件/附件"]
  n001{"连接冰箱的电源插座是否有电？"}
  n002{"有电"}
  n003{"随便选择一个其他档位看一下照明灯是否亮起"}
  n004{"是电脑温控的冰箱还是机械温控的冰箱？"}
  n005{"电脑温控"}
  n006{"部分冰箱有单独的电源开关，是否打开？"}
  n007{"当前的档位是否在"}
  n008{"？"}
  n009{"已打开"}
  n010{"ACC"}
  n011["建议检查配电箱中空开，或联系物业上门检查"]
  n012["派工"]
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 -->|有电| n003
  n003 --> n004
  n004 --> n005
  n005 -->|电脑温控| n006
  n006 --> n007
  n007 --> n008
  n008 --> n009
  n009 -->|已打开| n010
  n010 -->|ACC| n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 11A200000000, 126000000000, 131500000000, 1384V7000000, 160100X44000, 160100X51000, 160100X84000, 160100X89000, 160100X95000, 17X100000000, 190000000000, 19001W000000 | true |

## Source Trace

- Source slide: Slide 2, Slide 7, Slide 9, Slide 12
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_1.普通冰箱故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-05/standard-refrigerator-skill-pack-v1/skills/standard-refrigerator-accessory.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
