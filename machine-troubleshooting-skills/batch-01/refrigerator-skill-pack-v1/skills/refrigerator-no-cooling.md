---
name: refrigerator-no-cooling
description: Use when diagnosing refrigerator powered-on but no-cooling issues from the enterprise troubleshooting source flow.
entry_keywords: ["冰箱", "不制冷", "冷冻室", "冷藏室", "保鲜室"]
---

# Refrigerator No Cooling

## Source

```yaml
source_batch: batch-01
source_file: source-ppts/raw/zip-new-folder/新建文件夹/1.普通冰箱故障树_V1.0.pptx
source_page_or_node: Slides 3-4
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_1.普通冰箱故障树_V1.0.md
```

## Applicability

- Applies when: 用户描述冰箱通电但冷藏室、冷冻室或保鲜室不制冷。
- Does not apply when: 用户描述完全不通电，需路由至 `refrigerator-no-power`。

## User Information To Collect

- 设备型号
- 不制冷区域
- 是否通电
- 是否报警或显示 E 代码
- 最近是否移动、断电、清洁或调整温度

## Source-Confirmed Decision Notes

- 入口区分电脑温控和机械温控。
- 需确认是整个冰箱、冷藏室、冷冻室或保鲜室不制冷。
- 需确认冰箱是否一直保持通电、是否停过电、门是否关好。
- 冷冻室不制冷时，源 PPT 要求询问融化食物中是否有雪糕；若只有雪糕异常，需解释雪糕成分特殊。
- 源 PPT 包含断电 5 分钟后重启、观察 1-2 小时、ACC、派工、用户接受/不接受等分支；精确连接需视觉复核。

## DC Codes

```yaml
dc_codes:
  - code: "1260001XZ000"
    description: "Inadequate cooling performance, all compartments / 整个冰箱不制冷"
  - code: "126000000000"
    description: "Temperature too high / no cooling / 不制冷"
  - code: "126200000000"
    description: "Inadequate cooling performance, freezer compartment / 冷冻不制冷"
  - code: "126100000000"
    description: "Inadequate cooling performance, refrigerator compartment / 冷藏不制冷"
```

## Variables

```yaml
- variable_name: power_status
  type: boolean
  description: 电源是否正常
- variable_name: cooling_area
  type: string
  description: 不制冷区域
- variable_name: error_code
  type: string
  description: 显示屏 E 代码或报警信息
```

## Flow

```mermaid
flowchart TD
  A["Start: 冰箱不制冷"] --> B["确认是否通电"]
  B --> C{"电源是否正常"}
  C -->|No| D["路由至 refrigerator-no-power"]
  C -->|Yes| E["继续按源 PPT 节点排查"]
  E --> F["needs_source_confirmation: true"]
```

## Execution Output

```yaml
output:
  target_skill: refrigerator-no-cooling
  dc_code: null
  action_type: unknown
  video_required: false
  variables:
    device_type: "冰箱"
    issue_type: "不制冷"
  needs_source_confirmation: true
```
