---
name: built-in-beverage-machine-no-cooling-flow
device_type: 嵌饮机
issue_type: 不制冷
source_batch: batch-08
source_file: zip-new-folder/新建文件夹/嵌饮机故障树 V_1.00.pptx
needs_source_confirmation: true
entry_keywords:
  - "嵌饮机"
  - "不制冷"
  - "制冷差"
  - "冷藏"
  - "冷冻"
  - "保鲜"
---

# 嵌饮机 - 不制冷

## Trigger Keywords

- 嵌饮机
- 不制冷
- 制冷差
- 冷藏
- 冷冻
- 保鲜

## Flow

```mermaid
flowchart TD
  start["不制冷"]
  n001{"显示屏上冰水图标"}
  n002{"或按键"}
  n003{"亮不亮？"}
  n004{"不亮"}
  n005["长按“冰水”键"]
  n006{"秒，重新激活冰水功能"}
  n007["秒，激活冰水功能，再观察使用"]
  n008{"闪烁"}
  n009["派工"]
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 -->|或按键| n003
  n003 --> n004
  n004 -->|不亮| n005
  n005 --> n006
  n006 -->|秒，重新激活冰水功能| n007
  n007 --> n008
  n008 -->|闪烁| n009
  n009 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 126000000000, 17E000000E18 | false |

## Source Trace

- Source slide: Slide 2, Slide 8
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_嵌饮机故障树_V_1.00.md`
- Original generated skill: `machine-troubleshooting-skills/batch-08/built-in-beverage-machine-skill-pack-v1/skills/built-in-beverage-machine-no-cooling.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
