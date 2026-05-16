---
name: vacuum-cleaner-no-suction
description: Use when diagnosing vacuum cleaner no-suction or weak-suction issues from the enterprise troubleshooting source flow.
entry_keywords: ["吸尘器", "不吸尘", "吸力小", "堵塞"]
---

# Vacuum Cleaner No Suction

## Source

```yaml
source_batch: batch-02
source_file: source-ppts/raw/zip-new-folder/新建文件夹/吸尘器 V _1.0.pptx
source_page_or_node: Slide 5
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_吸尘器_V__1.0.md
```

## User Information To Collect

- 设备型号
- 吸力变化时间
- 尘杯和滤网状态
- 吸头或管路是否堵塞

## Source-Confirmed Decision Notes

- 先建议清理尘盒和地刷。
- 尘盒清洁：取出尘盒、清空杂物、可水洗但必须晾干。
- 地刷清洁：从地刷侧面取出滚刷，用剪刀剪断并清洁缠绕线头和毛发。
- 询问是否可以吸毛发或纸屑。
- 不能吸毛发或纸屑时，源 PPT 指向登记服务；寄修方案为寄主机和地刷，维修方案为清洁、调整或更换地刷。

## DC Codes

```yaml
dc_codes:
  - code: "A30000000000"
    description: "Result problem / 结果问题"
```

## Execution Output

```yaml
output:
  target_skill: vacuum-cleaner-no-suction
  dc_code: null
  action_type: unknown
  video_required: false
  variables:
    device_type: "吸尘器"
    issue_type: "不吸尘"
  needs_source_confirmation: true
```
