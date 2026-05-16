---
name: refrigerator-no-cooling-flow
device_type: 冰箱
issue_type: 不制冷
source_batch: batch-01
source_file: source-ppts/raw/zip-new-folder/新建文件夹/1.普通冰箱故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "冰箱"
  - "不制冷"
  - "冷冻室"
  - "冷藏室"
  - "保鲜室"
---

# 冰箱 - 不制冷

## Trigger Keywords

- 冰箱
- 不制冷
- 冷冻室
- 冷藏室
- 保鲜室

## Flow

```mermaid
flowchart TD
  start["不制冷"]
  n001{"入口区分电脑温控和机械温控"}
  n002{"需确认是整个冰箱、冷藏室、冷冻室或保鲜室不制冷"}
  n003{"需确认冰箱是否一直保持通电、是否停过电、门是否关好"}
  n004{"冷冻室不制冷时，源 PPT 要求询问融化食物中是否有雪糕；若只有雪糕异常，需解释雪糕成分特殊"}
  n005["源 PPT 包含断电 5 分钟后重启、观察 1-2 小时、ACC、派工、用户接受/不接受等分支；精确连接需视觉复核"]
  r001["结果：unknown"]
  start --> n001
  n001 --> n002
  n002 --> n003
  n003 --> n004
  n004 --> n005
  n005 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | unknown | 1260001XZ000, 126000000000, 126200000000, 126100000000 | false |

## Source Trace

- Source slide: Slides 3-4
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_1.普通冰箱故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-01/refrigerator-skill-pack-v1/skills/refrigerator-no-cooling.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
