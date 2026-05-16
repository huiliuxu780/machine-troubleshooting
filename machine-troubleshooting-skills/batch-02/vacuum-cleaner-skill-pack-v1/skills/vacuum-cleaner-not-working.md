---
name: vacuum-cleaner-not-working
description: Use when diagnosing vacuum cleaner not-working or no-power issues from the enterprise troubleshooting source flow.
entry_keywords: ["吸尘器", "不工作", "不通电"]
---

# Vacuum Cleaner Not Working

## Source

```yaml
source_batch: batch-02
source_file: source-ppts/raw/zip-new-folder/新建文件夹/吸尘器 V _1.0.pptx
source_page_or_node: Slide 3
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_吸尘器_V__1.0.md
```

## User Information To Collect

- 设备型号
- 是否充电或接电
- 指示灯状态
- 是否刚清洁尘杯或滤网

## Source-Confirmed Decision Notes

- 适用于无线（手持/立式）吸尘器，型号前缀包括 BCH、BBH、BBS。
- 先确认机器是完全没有反应还是工作一分钟左右就停。
- 工作一会儿就停：源 PPT 跳转“无法充电”，并提醒电池衰减。
- 完全没有反应：检查机身、把手或电池是否对接好，重新组装至听到“咔哒”声。
- 尘盒满可能导致不工作，建议清洁尘盒。
- 仍不工作：登记服务，寄修方案为寄主机和地刷，维修方案为更换主机。

## DC Codes

```yaml
dc_codes:
  - code: "17X000000000"
    description: "Malfunction / 不工作"
```

## Execution Output

```yaml
output:
  target_skill: vacuum-cleaner-not-working
  dc_code: null
  action_type: unknown
  video_required: false
  variables:
    device_type: "吸尘器"
    issue_type: "不工作"
  needs_source_confirmation: true
```
