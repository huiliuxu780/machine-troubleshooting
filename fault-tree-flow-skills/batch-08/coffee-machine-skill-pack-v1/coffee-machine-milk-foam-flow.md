---
name: coffee-machine-milk-foam-flow
device_type: 咖啡机
issue_type: 奶泡问题
source_batch: batch-08
source_file: zip-new-folder/新建文件夹/咖啡机 V_1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "咖啡机"
  - "奶泡问题"
  - "奶泡"
  - "奶泡效果不好"
  - "不出奶泡"
  - "牛奶泡沫不足"
---

# 咖啡机 - 奶泡问题

## Trigger Keywords

- 咖啡机
- 奶泡问题
- 奶泡
- 奶泡效果不好
- 不出奶泡
- 牛奶泡沫不足

## Flow

```mermaid
flowchart TD
  start["奶泡问题"]
  n001{"打发"}
  n002["奶泡建议使用冷藏过的全脂牛奶，再试试"]
  n003{"奶泡问题"}
  n004["可能是奶管堵塞了，建议清洁一下奶管或运行一次奶泡发生器清洁程序"]
  n005{"奶管已清洁"}
  n006["安排工程师上门检查"]
  n007{"用户接受"}
  n008["用户接受再观察使用"]
  n009{"看一下机器有没有英文代码提示？"}
  n010["跳转异常显示"]
  n011{"没有"}
  n012["建议清洁奶泡发生器再试一下"]
  r001["结果：dispatch"]
  start --> n001
  n001 -->|打发| n002
  n002 --> n003
  n003 -->|奶泡问题| n004
  n004 --> n005
  n005 -->|奶管已清洁| n006
  n006 --> n007
  n007 -->|用户接受| n008
  n008 --> n009
  n009 --> n010
  n010 --> n011
  n011 -->|没有| n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | A1X300000000, A30000000000, A30BN8000000 | false |

## Source Trace

- Source slide: Slide 8, Slide 9, Slide 2
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_咖啡机_V_1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-08/coffee-machine-skill-pack-v1/skills/coffee-machine-milk-foam.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
