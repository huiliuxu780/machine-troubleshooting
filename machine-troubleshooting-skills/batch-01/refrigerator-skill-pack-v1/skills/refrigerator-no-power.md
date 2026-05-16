---
name: refrigerator-no-power
description: Use when diagnosing refrigerator no-power or not-working issues from the enterprise troubleshooting source flow.
entry_keywords: ["冰箱", "不通电", "没电", "不工作"]
---

# Refrigerator No Power

## Source

```yaml
source_batch: batch-01
source_file: source-ppts/raw/zip-new-folder/新建文件夹/1.普通冰箱故障树_V1.0.pptx
source_page_or_node: Slide 2
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_1.普通冰箱故障树_V1.0.md
```

## Applicability

- Applies when: 用户描述冰箱不通电、无显示或完全不工作。
- Does not apply when: 冰箱通电但不制冷，需路由至 `refrigerator-no-cooling`。

## User Information To Collect

- 设备型号
- 插座和电源状态
- 显示屏是否亮起
- 是否跳闸或断电

## Source-Confirmed Decision Notes

- 先确认连接冰箱的电源插座是否有电。
- 插座无电：建议检查配电箱空开或联系物业上门检查。
- 插座有电：区分电脑温控和机械温控。
- 电脑温控：确认是否存在单独电源开关以及是否打开。
- 机械温控：确认当前档位是否为 `0`。
- 源 PPT 同时出现 ACC、派工、用户接受/不接受、视频无需节点；精确分支连接需视觉复核。

## DC Codes

```yaml
dc_codes:
  - code: "111100000000"
    description: "No Power (display or illumination does not work) / 不通电，显示屏和照明灯都不亮"
  - code: "11A200000000"
    description: "Power supply available but no start function / 通电但不启动"
```

## Execution Output

```yaml
output:
  target_skill: refrigerator-no-power
  dc_code: null
  action_type: unknown
  video_required: false
  variables:
    device_type: "冰箱"
    issue_type: "不通电"
  needs_source_confirmation: true
```
