---
name: disinfection-cabinet-not-working
description: Use when diagnosing disinfection cabinet not-working or no-power issues from the enterprise troubleshooting source flow.
entry_keywords: ["消毒柜", "不工作", "不通电"]
---

# Disinfection Cabinet Not Working

## Source

```yaml
source_batch: batch-02
source_file: source-ppts/raw/zip-new-folder/新建文件夹/消毒柜故障树_V1.0.pptx
source_page_or_node: Slides 3-4
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_消毒柜故障树_V1.0.md
```

## User Information To Collect

- 设备型号
- 电源状态
- 显示屏状态
- 门体是否关闭

## Source-Confirmed Decision Notes

- 不通电：询问厨房其他电器是否通电。
- 厨房插座没有电：联系物业或电工进行电路检查。
- 厨房其他插座有电：源 PPT 指向工程师上门检查。
- 通电不工作：检查餐具是否放到位、门是否关到位。
- 重新关门可以工作：建议观察使用。
- 重新关门仍不能工作：源 PPT 存在门结构损坏 DC。
- 显示异常时跳转显示异常故障树。

## DC Codes

```yaml
dc_codes:
  - code: "111100000000"
    description: "No Power (display or illumination does not work) / 不通电"
  - code: "160100X36000"
    description: "Mechanical damage, door / 门结构损坏"
```

## Execution Output

```yaml
output:
  target_skill: disinfection-cabinet-not-working
  dc_code: null
  action_type: unknown
  video_required: false
  variables:
    device_type: "消毒柜"
    issue_type: "不工作"
  needs_source_confirmation: true
```
