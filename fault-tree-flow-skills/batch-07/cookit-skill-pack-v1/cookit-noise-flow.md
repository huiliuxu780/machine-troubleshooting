---
name: cookit-noise-flow
device_type: Cookit 智能烹饪机
issue_type: 声音问题
source_batch: batch-07
source_file: zip-new-folder/新建文件夹/Cookit智能烹饪机_1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "Cookit 智能烹饪机"
  - "声音问题"
  - "声音"
  - "噪音"
  - "异响"
  - "振动"
---

# Cookit 智能烹饪机 - 声音问题

## Trigger Keywords

- Cookit 智能烹饪机
- 声音问题
- 声音
- 噪音
- 异响
- 振动

## Flow

```mermaid
flowchart TD
  start["声音问题"]
  n001{"听得到的是什么样的异响呢？"}
  n002["如果使用双联打发头处理糖霜或面粉等食材，可能会影响其旋转功能。摩擦增加会引起吱吱的响声"]
  n003["建议在"]
  n004["登记服务"]
  n005{"其他响声或振动"}
  n006["建议"]
  n007{"不工作"}
  n008["寄修方案：寄整机"]
  n009{"使用电吹风等小家电测试一下机器电源插座是否有电？"}
  n010["建议专业的电工或者物业检查家中的电源"]
  n011["登记服务"]
  n012{"连接问题"}
  r001["结果：unknown"]
  start --> n001
  n001 --> n002
  n002 --> n003
  n003 --> n004
  n004 --> n005
  n005 -->|其他响声或振动| n006
  n006 --> n007
  n007 -->|不工作| n008
  n008 --> n009
  n009 --> n010
  n010 --> n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | unknown | 111100000000, 11F000000000, 131500000000, 140000000000, 17E000000000, 17E000000AE7, 17E000000AE8, 17E000000AF2, 17E000000AF5, 17E000000AF7, MCC9555FWC | false |

## Source Trace

- Source slide: Slide 5, Slide 2, Slide 3, Slide 4
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_Cookit智能烹饪机_1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-07/cookit-skill-pack-v1/skills/cookit-noise.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
