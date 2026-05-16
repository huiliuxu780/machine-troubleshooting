---
name: disinfection-cabinet-display-error
description: Use when diagnosing disinfection cabinet display abnormality or E-code issues from the enterprise troubleshooting source flow.
entry_keywords: ["消毒柜", "显示异常", "E代码", "报错"]
---

# Disinfection Cabinet Display Error

## Source

```yaml
source_batch: batch-02
source_file: source-ppts/raw/zip-new-folder/新建文件夹/消毒柜故障树_V1.0.pptx
source_page_or_node: Slide 10
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_消毒柜故障树_V1.0.md
```

## User Information To Collect

- 设备型号
- 显示内容
- E 代码
- 报错出现时机

## Source-Confirmed Decision Notes

- 询问显示屏具体显示。
- `88:88/00:00`：这是时钟设定提醒，需按时钟键并用 `+/-` 调整到当前时间。
- `00 / 88`：源 PPT 说明当前程序已结束或待机显示，通常正常。
- 显示钥匙图标：童锁，长按钥匙图标约 5 秒解锁。
- 显示箭头图标：预约功能，按住箭头按键 3 秒取消预约。
- 黑屏且拉开门照明灯不亮：跳转“不通电”故障树。

## DC Codes

```yaml
dc_codes:
  - code: "13X600000000"
    description: "Light / display problems / 灯/显示问题"
  - code: "160100X01000"
    description: "Source PPT lists this code near display abnormality; exact label requires visual validation"
```

## Execution Output

```yaml
output:
  target_skill: disinfection-cabinet-display-error
  dc_code: null
  action_type: unknown
  video_required: false
  variables:
    device_type: "消毒柜"
    issue_type: "显示异常/E代码"
  needs_source_confirmation: true
```
