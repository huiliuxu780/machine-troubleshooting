---
name: warming-drawer-no-heating
description: Use when diagnosing warming drawer no-heating issues from the enterprise troubleshooting source flow.
entry_keywords: ["暖碟抽屉", "不加热", "温度低", "无热量"]
---

# Warming Drawer No Heating

## Source

```yaml
source_batch: batch-01
source_file: source-ppts/raw/zip-new-folder/新建文件夹/暖碟抽屉V_1.0.pptx
source_page_or_node: Slides 3-4
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_暖碟抽屉V_1.0.md
```

## User Information To Collect

- 设备型号
- 选择的模式和温度
- 加热时间
- 抽屉是否关闭到位

## Source-Confirmed Decision Notes

- 询问机器内部右侧旋钮调在几档。
- `0` 档代表关闭加热功能，建议调至 `1~4` 档观察。
- 刚通电 15 分钟内，建议再观察约 10 分钟。
- 加热不足/慢时，建议选择 `3~4` 档并观察 `10~25` 分钟。
- 用户不接受解释或仍加热不足时，源 PPT 指向工程师上门检查。

## DC Codes

```yaml
dc_codes:
  - code: "A11000000000"
    description: "No heating / Water too cold / 不加热"
```

## Execution Output

```yaml
output:
  target_skill: warming-drawer-no-heating
  dc_code: null
  action_type: unknown
  video_required: false
  variables:
    device_type: "暖碟抽屉"
    issue_type: "不加热"
  needs_source_confirmation: true
```
