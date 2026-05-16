---
name: warming-drawer-no-heating-flow
device_type: 暖碟抽屉
issue_type: 不加热
source_batch: batch-01
source_file: source-ppts/raw/zip-new-folder/新建文件夹/暖碟抽屉V_1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "暖碟抽屉"
  - "不加热"
  - "温度低"
---

# 暖碟抽屉 - 不加热

## Trigger Keywords

- 暖碟抽屉
- 不加热
- 温度低

## Flow

```mermaid
flowchart TD
  start["不加热"]
  n001{"询问机器内部右侧旋钮调在几档"}
  n002["`0` 档代表关闭加热功能，建议调至 `1~4` 档观察"]
  n003["刚通电 15 分钟内，建议再观察约 10 分钟"]
  n004["加热不足/慢时，建议选择 `3~4` 档并观察 `10~25` 分钟"]
  n005["用户不接受解释或仍加热不足时，源 PPT 指向工程师上门检查"]
  r001["结果：unknown"]
  start --> n001
  n001 --> n002
  n002 --> n003
  n003 --> n004
  n004 --> n005
  n005 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | unknown | A11000000000 | false |

## Source Trace

- Source slide: Slides 3-4
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_暖碟抽屉V_1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-01/warming-drawer-skill-pack-v1/skills/warming-drawer-no-heating.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
