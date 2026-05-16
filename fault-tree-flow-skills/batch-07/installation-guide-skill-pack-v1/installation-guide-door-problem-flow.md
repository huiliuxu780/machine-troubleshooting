---
name: installation-guide-door-problem-flow
device_type: 安装操作指南
issue_type: 门问题
source_batch: batch-07
source_file: zip-new-folder/新建文件夹/各产品组安装操作指南-new.pptx
needs_source_confirmation: true
entry_keywords:
  - "安装操作指南"
  - "门问题"
  - "门打不开"
  - "门关不上"
  - "门关不严"
  - "门体"
  - "门"
---

# 安装操作指南 - 门问题

## Trigger Keywords

- 安装操作指南
- 门问题
- 门打不开
- 门关不上
- 门关不严
- 门体
- 门

## Flow

```mermaid
flowchart TD
  start["门问题"]
  n001{"机器进水需要有一个水龙头，从工程师处直接购买，或者自己提前备一个。看是让师傅带上吗？"}
  n002{"是西门子"}
  n003{"博世能用的吗？（也可以这样问：规格是出水口带三圈以上外螺纹六分口径的吗？"}
  n004["建议从工程师处购买原厂配件，品质更有保障"]
  n005["让工程师带水龙头备用，用到的话支付材料费即可。工程师会出示收费明细，核对后支付"]
  n006{"工程师上门会为确认，也会带上转接头和水龙头备用，用到的话收费。工程师会出示收费明细，核对后再支付"}
  n007{"准备一个西门子"}
  n008["备注了，如用到材料收取材料费。工程师会出示收费明细，核对后再支付"]
  n009{"有，不确定是否能用"}
  n010{"工程师带上门"}
  n011{"是的"}
  n012["安排工程师上门"]
  r001["结果：transfer"]
  start --> n001
  n001 --> n002
  n002 --> n003
  n003 --> n004
  n004 --> n005
  n005 --> n006
  n006 --> n007
  n007 -->|准备一个西门子| n008
  n008 --> n009
  n009 --> n010
  n010 -->|工程师带上门| n011
  n011 -->|是的| n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | transfer | 4008206017 | false |

## Source Trace

- Source slide: Slide 1, Slide 13, Slide 2, Slide 3
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_各产品组安装操作指南-new.md`
- Original generated skill: `machine-troubleshooting-skills/batch-07/installation-guide-skill-pack-v1/skills/installation-guide-door-problem.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
