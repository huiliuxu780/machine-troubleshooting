---
name: built-in-beverage-machine-no-power-flow
device_type: 嵌饮机
issue_type: 不通电
source_batch: batch-08
source_file: zip-new-folder/新建文件夹/嵌饮机故障树 V_1.00.pptx
needs_source_confirmation: true
entry_keywords:
  - "嵌饮机"
  - "不通电"
  - "没电"
  - "不显示"
---

# 嵌饮机 - 不通电

## Trigger Keywords

- 嵌饮机
- 不通电
- 没电
- 不显示

## Flow

```mermaid
flowchart TD
  start["不通电"]
  n001["检查家中"]
  n002{"厨房其他电器是否有电？"}
  n003{"不工作"}
  n004{"主电源已打开，显示屏有显示"}
  n005["机器是正常的，建议再观察使用"]
  n006["建议找物业或者专业电工检查家里电路问题"]
  n007{"插座没电"}
  n008["派工"]
  n009{"检查机器的主电源开关是否已经打开了？（如图"}
  n010{"Internal"}
  n011{"杯满即停"}
  n012["跳转异常显示"]
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 --> n003
  n003 -->|不工作| n004
  n004 -->|主电源已打开，显示屏有显示| n005
  n005 --> n006
  n006 --> n007
  n007 -->|插座没电| n008
  n008 --> n009
  n009 --> n010
  n010 -->|Internal| n011
  n011 -->|杯满即停| n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000 | false |

## Source Trace

- Source slide: Slide 3, Slide 16, Slide 2
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_嵌饮机故障树_V_1.00.md`
- Original generated skill: `machine-troubleshooting-skills/batch-08/built-in-beverage-machine-skill-pack-v1/skills/built-in-beverage-machine-no-power.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
