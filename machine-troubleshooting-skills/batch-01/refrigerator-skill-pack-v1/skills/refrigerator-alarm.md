---
name: refrigerator-alarm
description: Use when diagnosing refrigerator alarm, beep, or warning prompt issues from the enterprise troubleshooting source flow.
entry_keywords: ["冰箱", "报警", "蜂鸣", "提示音"]
---

# Refrigerator Alarm

## Source

```yaml
source_batch: batch-01
source_file: source-ppts/raw/zip-new-folder/新建文件夹/1.普通冰箱故障树_V1.0.pptx
source_page_or_node: Slide 7
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_1.普通冰箱故障树_V1.0.md
```

## Applicability

- Applies when: 用户描述冰箱报警、蜂鸣或显示警示信息。
- Does not apply when: 用户仅描述制冷效果差且无报警。

## User Information To Collect

- 设备型号
- 报警形式
- 显示内容或 E 代码
- 门体是否关闭
- 最近是否断电或调整设置

## Source-Confirmed Decision Notes

- 先确认显示屏上“报警”字符是否亮起。
- 源 PPT 说明可能由内部温度升高引起，例如停过电或一次放入过多待冷却食物。
- 源 PPT 包含观察 2-3 小时、工程师上门、需要配件等分支；精确连接需视觉复核。

## Execution Output

```yaml
output:
  target_skill: refrigerator-alarm
  dc_code: null
  action_type: unknown
  video_required: false
  variables:
    device_type: "冰箱"
    issue_type: "报警"
  needs_source_confirmation: true
```
