---
name: cookit-not-working-flow
device_type: Cookit 智能烹饪机
issue_type: 不工作
source_batch: batch-07
source_file: zip-new-folder/新建文件夹/Cookit智能烹饪机_1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "Cookit 智能烹饪机"
  - "不工作"
  - "不启动"
  - "通电不工作"
---

# Cookit 智能烹饪机 - 不工作

## Trigger Keywords

- Cookit 智能烹饪机
- 不工作
- 不启动
- 通电不工作

## Flow

```mermaid
flowchart TD
  start["不工作"]
  n001{"显示什么故障代码？"}
  n002["建议"]
  n003{"到锅内温度过高。机器不可用于油炸"}
  n004["建议待机"]
  n005{"提醒用户对照位置检查，有二张照片足够，一张是传感器有没有食物，第二张是看底部探针有没有脏"}
  n006{"E2205"}
  n007["建议将电源插头拔掉，等待"]
  n008["登记服务"]
  n009{"连接问题"}
  n010["寄修方案：寄整机"]
  n011{"听得到的是什么样的异响呢？"}
  n012["如果使用双联打发头处理糖霜或面粉等食材，可能会影响其旋转功能。摩擦增加会引起吱吱的响声"]
  r001["结果：unknown"]
  start --> n001
  n001 --> n002
  n002 --> n003
  n003 -->|到锅内温度过高。机器不可用于油炸| n004
  n004 --> n005
  n005 --> n006
  n006 -->|E2205| n007
  n007 --> n008
  n008 --> n009
  n009 -->|连接问题| n010
  n010 --> n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | unknown | 131500000000, 140000000000, 17E000000000, 17E000000AE7, 17E000000AE8, 17E000000AF2, 17E000000AF5, 17E000000AF7, H10000000000, MCC9555FWC | false |

## Source Trace

- Source slide: Slide 2, Slide 4, Slide 5, Slide 6
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_Cookit智能烹饪机_1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-07/cookit-skill-pack-v1/skills/cookit-not-working.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
