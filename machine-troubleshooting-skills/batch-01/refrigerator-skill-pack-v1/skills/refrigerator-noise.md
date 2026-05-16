---
name: refrigerator-noise
description: Use when diagnosing refrigerator noise or abnormal-sound issues from the enterprise troubleshooting source flow.
entry_keywords: ["冰箱", "噪音", "异响", "声音大"]
---

# Refrigerator Noise

## Source

```yaml
source_batch: batch-01
source_file: source-ppts/raw/zip-new-folder/新建文件夹/1.普通冰箱故障树_V1.0.pptx
source_page_or_node: Slide 6
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_1.普通冰箱故障树_V1.0.md
```

## Applicability

- Applies when: 用户描述冰箱噪音、异响或声音异常。
- Does not apply when: 用户描述报警提示音，需路由至 `refrigerator-alarm`。

## User Information To Collect

- 设备型号
- 噪音位置
- 噪音出现时机
- 是否刚安装、移动或除霜

## Source-Confirmed Decision Notes

- 先解释冰箱运行中可能存在压缩机嗡嗡声、气流/水流声、风扇声。
- 询问声音是持续一段时间还是偶尔一声。
- 询问是否属于夜间环境安静导致的感知变大。
- 源 PPT 标记部分噪音分支已有视频，部分为视频无需。
- 源 PPT 包含 ACC、派工、用户接受/不接受分支；精确连接需视觉复核。

## DC Codes

```yaml
dc_codes:
  - code: "140000000000"
    description: "Noise / 噪音"
  - code: "144000000000"
    description: "Humming noise / 嗡嗡声"
  - code: "140020000000"
    description: "Other noises, sporadically / 其他噪音，偶尔的（没有周期性）"
```

## Execution Output

```yaml
output:
  target_skill: refrigerator-noise
  dc_code: null
  action_type: unknown
  video_required: false
  variables:
    device_type: "冰箱"
    issue_type: "噪音"
  needs_source_confirmation: true
```
