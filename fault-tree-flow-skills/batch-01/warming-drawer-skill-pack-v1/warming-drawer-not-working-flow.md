---
name: warming-drawer-not-working-flow
device_type: 暖碟抽屉
issue_type: 不工作
source_batch: batch-01
source_file: source-ppts/raw/zip-new-folder/新建文件夹/暖碟抽屉V_1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "暖碟抽屉"
  - "不工作"
  - "不通电"
---

# 暖碟抽屉 - 不工作

## Trigger Keywords

- 暖碟抽屉
- 不工作
- 不通电

## Flow

```mermaid
flowchart TD
  start["不工作"]
  n001{"源入口包括不通电、无电源线、通电不加热"}
  n002{"询问抽屉右侧是否有旋钮开关"}
  n003{"用家中其他小电器测试插座是否通电"}
  n004{"无旋钮开关时，源 PPT 指出这是烤箱抽屉，没有电源线，不具有加热功能"}
  n005["插座有电但电源灯不亮时，源 PPT 指向工程师上门检查"]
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
| r001 | unknown | 111100000000 | false |

## Source Trace

- Source slide: Slides 1-2
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_暖碟抽屉V_1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-01/warming-drawer-skill-pack-v1/skills/warming-drawer-not-working.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
