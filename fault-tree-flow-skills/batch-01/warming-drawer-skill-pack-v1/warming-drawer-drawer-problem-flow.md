---
name: warming-drawer-drawer-problem-flow
device_type: 暖碟抽屉
issue_type: 抽屉问题
source_batch: batch-01
source_file: source-ppts/raw/zip-new-folder/新建文件夹/暖碟抽屉V_1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "抽屉问题"
  - "暖碟抽屉"
  - "抽屉"
  - "打不开"
  - "关不上"
---

# 暖碟抽屉 - 抽屉问题

## Trigger Keywords

- 抽屉问题
- 暖碟抽屉
- 抽屉
- 打不开
- 关不上

## Flow

```mermaid
flowchart TD
  start["抽屉问题"]
  n001{"电源指示灯闪烁时，询问抽屉是拉开还是关闭状态"}
  n002["抽屉拉开时，指示灯闪烁是正常现象，建议观察使用"]
  n003["抽屉关闭仍异常时，源 PPT 指向工程师上门检查"]
  n004["抽屉前面板或抽屉底板损坏时，源 PPT 要求暂停使用并安排工程师上门检查"]
  r001["结果：unknown"]
  start --> n001
  n001 --> n002
  n002 --> n003
  n003 --> n004
  n004 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | unknown | 17E000000Y25, 160100000000 | false |

## Source Trace

- Source slide: Slides 5-7
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_暖碟抽屉V_1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-01/warming-drawer-skill-pack-v1/skills/warming-drawer-drawer-problem.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
