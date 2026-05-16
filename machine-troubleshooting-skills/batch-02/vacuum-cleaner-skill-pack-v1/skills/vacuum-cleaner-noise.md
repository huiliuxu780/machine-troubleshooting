---
name: vacuum-cleaner-noise
description: Use when diagnosing vacuum cleaner noise or abnormal-sound issues from the enterprise troubleshooting source flow.
entry_keywords: ["吸尘器", "噪音", "异响", "声音大"]
---

# Vacuum Cleaner Noise

## Source

```yaml
source_batch: batch-02
source_file: source-ppts/raw/zip-new-folder/新建文件夹/吸尘器 V _1.0.pptx
source_page_or_node: Slide 4
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_吸尘器_V__1.0.md
```

## User Information To Collect

- 设备型号
- 噪音位置
- 是否伴随吸力下降
- 是否更换或清洁过附件

## Source-Confirmed Decision Notes

- 询问用户是觉得声音比以前大，还是出现其他异响。
- 尖锐/碰撞声：源 PPT 指向派工/登记服务。
- 电机工作会有嗡嗡声，档速不同声音大小不同。
- 声音比以前大：建议清洁尘盒和地刷，可能是尘盒满或毛发缠绕。
- 不接受解释或清洁后仍异常：登记服务；寄修方案为寄主机和地刷，维修方案为更换主机。

## DC Codes

```yaml
dc_codes:
  - code: "140000000000"
    description: "Noise / 噪音"
```

## Execution Output

```yaml
output:
  target_skill: vacuum-cleaner-noise
  dc_code: null
  action_type: unknown
  video_required: false
  variables:
    device_type: "吸尘器"
    issue_type: "噪音"
  needs_source_confirmation: true
```
