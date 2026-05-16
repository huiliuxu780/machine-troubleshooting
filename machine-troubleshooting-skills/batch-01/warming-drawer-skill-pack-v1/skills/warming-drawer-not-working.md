---
name: warming-drawer-not-working
description: Use when diagnosing warming drawer not-working or no-power issues from the enterprise troubleshooting source flow.
entry_keywords: ["暖碟抽屉", "不工作", "不通电"]
---

# Warming Drawer Not Working

## Source

```yaml
source_batch: batch-01
source_file: source-ppts/raw/zip-new-folder/新建文件夹/暖碟抽屉V_1.0.pptx
source_page_or_node: Slides 1-2
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_暖碟抽屉V_1.0.md
```

## User Information To Collect

- 设备型号
- 是否通电
- 控制面板状态
- 最近操作或安装状态

## Source-Confirmed Decision Notes

- 源入口包括不通电、无电源线、通电不加热。
- 询问抽屉右侧是否有旋钮开关。
- 用家中其他小电器测试插座是否通电。
- 无旋钮开关时，源 PPT 指出这是烤箱抽屉，没有电源线，不具有加热功能。
- 插座有电但电源灯不亮时，源 PPT 指向工程师上门检查。

## DC Codes

```yaml
dc_codes:
  - code: "111100000000"
    description: "No Power (display or illumination does not work) / 不通电"
```

## Execution Output

```yaml
output:
  target_skill: warming-drawer-not-working
  dc_code: null
  action_type: unknown
  video_required: false
  variables:
    device_type: "暖碟抽屉"
    issue_type: "不工作"
  needs_source_confirmation: true
```
