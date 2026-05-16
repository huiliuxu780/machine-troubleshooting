---
name: steam-oven-not-working-flow
device_type: 蒸箱
issue_type: 不工作
source_batch: batch-05
source_file: zip-new-folder/新建文件夹/09-蒸箱故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "蒸箱"
  - "不工作"
  - "不启动"
  - "通电不工作"
---

# 蒸箱 - 不工作

## Trigger Keywords

- 蒸箱
- 不工作
- 不启动
- 通电不工作

## Flow

```mermaid
flowchart TD
  start["不工作"]
  n001{"机器内部有加热声音和蒸汽吗？"}
  n002["机器正在工作，当内部温度达到设定温度后，设置的工作时间才会倒计时。建议再观察使用"]
  n003{"通电但不启动"}
  n004["跳转到“显示"]
  n005{"按键无反应"}
  n006["机器是正常的，建议再观察使用"]
  n007{"如用户询问为什么不显示北京时间？解释：可能是开启了时钟隐藏功能。（待机状态下，部分蒸汽炉的时钟是可以被隐藏的，参考说明书基础设…"}
  n008{"检查家中其它电源插座是否有电？"}
  n009["联系电工或物业检查电路后，再试一下机器"]
  n010["安排工程师上门检查"]
  n011["按下"]
  n012{"程序后是否"}
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 --> n003
  n003 -->|通电但不启动| n004
  n004 --> n005
  n005 -->|按键无反应| n006
  n006 --> n007
  n007 --> n008
  n008 --> n009
  n009 --> n010
  n010 --> n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 11A200000000, 130000000000, 17E000000000, 17E00000000C, 17E0000000F8, 17E000000AA5, 17E000000E11, 17E000000Y06, 17E000000Y29, 17E000000Y39, CD143KBT0W, CD143KBT1W, CD273GBS0W, CD289ABS0W, CD373GBS0W, CD543KBT1W, CD573GBS0W, CD578GBS0W, CD589ABS0W, CDA589BS6W, CDG573BR0W, CDG578BS0W, CS0AN2AS1W, CS0T5MAB2W, CS289ABS0W, CS289ABS6W, CS2R5E5W2W, CS389ABS0W, CS589ABS0H, CS589ABS6W, CS6K5R7B2W, CS8J4DNB1W, CSA589BB6W, CSA589BS0W, CSA589BS6W, CSK5R46R2W, CSR5E68G2W | true |

## Source Trace

- Source slide: Slide 3, Slide 2, Slide 4, Slide 7
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_09-蒸箱故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-05/steam-oven-skill-pack-v1/skills/steam-oven-not-working.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
