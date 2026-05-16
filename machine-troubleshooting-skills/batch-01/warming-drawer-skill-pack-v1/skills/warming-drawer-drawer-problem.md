---
name: warming-drawer-drawer-problem
description: Use when diagnosing warming drawer open, close, or drawer operation issues from the enterprise troubleshooting source flow.
entry_keywords: ["暖碟抽屉", "抽屉", "打不开", "关不上"]
---

# Warming Drawer Drawer Problem

## Source

```yaml
source_batch: batch-01
source_file: source-ppts/raw/zip-new-folder/新建文件夹/暖碟抽屉V_1.0.pptx
source_page_or_node: Slides 5-7
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_暖碟抽屉V_1.0.md
```

## User Information To Collect

- 设备型号
- 抽屉是打不开、关不上还是卡滞
- 是否有异物阻挡
- 最近是否安装或移动

## Source-Confirmed Decision Notes

- 电源指示灯闪烁时，询问抽屉是拉开还是关闭状态。
- 抽屉拉开时，指示灯闪烁是正常现象，建议观察使用。
- 抽屉关闭仍异常时，源 PPT 指向工程师上门检查。
- 抽屉前面板或抽屉底板损坏时，源 PPT 要求暂停使用并安排工程师上门检查。

## DC Codes

```yaml
dc_codes:
  - code: "17E000000Y25"
    description: "Power setting flashes / 电源灯闪烁"
  - code: "160100000000"
    description: "Damaged part / 部件损坏"
```

## Execution Output

```yaml
output:
  target_skill: warming-drawer-drawer-problem
  dc_code: null
  action_type: unknown
  video_required: false
  variables:
    device_type: "暖碟抽屉"
    issue_type: "抽屉问题"
  needs_source_confirmation: true
```
