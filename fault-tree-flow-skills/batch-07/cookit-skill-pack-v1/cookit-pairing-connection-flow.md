---
name: cookit-pairing-connection-flow
device_type: Cookit 智能烹饪机
issue_type: 配对/连接问题
source_batch: batch-07
source_file: zip-new-folder/新建文件夹/Cookit智能烹饪机_1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "Cookit 智能烹饪机"
  - "配对/连接问题"
  - "配对"
  - "连接"
  - "联网"
  - "wifi"
  - "WiFi"
---

# Cookit 智能烹饪机 - 配对/连接问题

## Trigger Keywords

- Cookit 智能烹饪机
- 配对/连接问题
- 配对
- 连接
- 联网
- wifi
- WiFi

## Flow

```mermaid
flowchart TD
  start["配对/连接问题"]
  n001{"使用电吹风等小家电测试一下机器电源插座是否有电？"}
  n002["建议专业的电工或者物业检查家中的电源"]
  n003["登记服务"]
  n004{"连接问题"}
  n005["寄修方案：寄整机"]
  n006{"显示什么故障代码？"}
  n007["建议"]
  n008{"到锅内温度过高。机器不可用于油炸"}
  n009["建议待机"]
  n010{"提醒用户对照位置检查，有二张照片足够，一张是传感器有没有食物，第二张是看底部探针有没有脏"}
  n011{"E2205"}
  n012["建议将电源插头拔掉，等待"]
  r001["结果：unknown"]
  start --> n001
  n001 --> n002
  n002 --> n003
  n003 --> n004
  n004 -->|连接问题| n005
  n005 --> n006
  n006 --> n007
  n007 --> n008
  n008 -->|到锅内温度过高。机器不可用于油炸| n009
  n009 --> n010
  n010 --> n011
  n011 -->|E2205| n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | unknown | 111100000000, 11F000000000, 131500000000, 140000000000, 17E000000000, 17E000000AE7, 17E000000AE8, 17E000000AF2, 17E000000AF5, 17E000000AF7, MCC9555FWC | false |

## Source Trace

- Source slide: Slide 2, Slide 3, Slide 4, Slide 5
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_Cookit智能烹饪机_1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-07/cookit-skill-pack-v1/skills/cookit-pairing-connection.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
