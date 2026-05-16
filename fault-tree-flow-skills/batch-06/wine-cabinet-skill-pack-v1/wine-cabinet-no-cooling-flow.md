---
name: wine-cabinet-no-cooling-flow
device_type: 酒柜
issue_type: 不制冷
source_batch: batch-06
source_file: zip-new-folder/新建文件夹/4.酒柜故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "酒柜"
  - "不制冷"
  - "制冷差"
  - "冷藏"
  - "冷冻"
  - "保鲜"
---

# 酒柜 - 不制冷

## Trigger Keywords

- 酒柜
- 不制冷
- 制冷差
- 冷藏
- 冷冻
- 保鲜

## Flow

```mermaid
flowchart TD
  start["不制冷"]
  n001{"的酒柜是调档位的还是直接调节温度的？"}
  n002{"调档位的"}
  n003{"调温度的"}
  n004["建议把温度稍微调低后再观察一段时间"]
  n005{"调至较高档位"}
  n006["把档位调高再观察一段时间，档位越高，温度越低"]
  n007{"ACC"}
  n008["派工"]
  n009{"酒柜的显示屏亮吗？"}
  n010{"、显示屏不亮"}
  n011{"、无显示屏"}
  n012{"按一下酒柜上的总电源开关（如图），观察照明灯是否会亮？"}
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 -->|调档位的| n003
  n003 -->|调温度的| n004
  n004 --> n005
  n005 -->|调至较高档位| n006
  n006 --> n007
  n007 -->|ACC| n008
  n008 --> n009
  n009 --> n010
  n010 -->|、显示屏不亮| n011
  n011 -->|、无显示屏| n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 126000000000, 126100000000, 131500000000, 1384V9000000, 160100X44000, 160100X51000, 160100X84000, 17O700000000, 17X100000000, B2C200000000 | false |

## Source Trace

- Source slide: Slide 5, Slide 11, Slide 2, Slide 6
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_4.酒柜故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-06/wine-cabinet-skill-pack-v1/skills/wine-cabinet-no-cooling.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
