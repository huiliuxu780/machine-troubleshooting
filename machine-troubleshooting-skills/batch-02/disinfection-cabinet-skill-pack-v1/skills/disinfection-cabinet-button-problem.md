---
name: disinfection-cabinet-button-problem
description: Use when diagnosing disinfection cabinet button, touch, or control-response issues from the enterprise troubleshooting source flow.
entry_keywords: ["消毒柜", "按键", "不响应", "触控"]
---

# Disinfection Cabinet Button Problem

## Source

```yaml
source_batch: batch-02
source_file: source-ppts/raw/zip-new-folder/新建文件夹/消毒柜故障树_V1.0.pptx
source_page_or_node: Slide 9
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_消毒柜故障树_V1.0.md
```

## User Information To Collect

- 设备型号
- 按键类型
- 是否有显示
- 是否童锁或模式锁定

## Source-Confirmed Decision Notes

- 询问操作按键时是否能听到按键音。
- 无按键音/所有按键没有反应：检查按键面板是否有水渍或脏物，用干抹布擦干净后再试。
- 有按键音/按键不灵敏：确认显示屏是否有童锁显示。
- 童锁开启：长按钥匙图标约 5 秒解锁。
- 清洁无效或未开启童锁仍异常时，源 PPT 指向工程师上门检查。

## DC Codes

```yaml
dc_codes:
  - code: "1500H8000000"
    description: "Operation problem: sensitivity of button / sensor / 按键不灵"
```

## Execution Output

```yaml
output:
  target_skill: disinfection-cabinet-button-problem
  dc_code: null
  action_type: unknown
  video_required: false
  variables:
    device_type: "消毒柜"
    issue_type: "按键不响应"
  needs_source_confirmation: true
```
