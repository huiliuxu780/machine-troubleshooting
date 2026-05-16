---
name: disinfection-cabinet-not-working-flow
device_type: 消毒柜
issue_type: 不工作
source_batch: batch-02
source_file: source-ppts/raw/zip-new-folder/新建文件夹/消毒柜故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "消毒柜"
  - "不工作"
  - "不通电"
---

# 消毒柜 - 不工作

## Trigger Keywords

- 消毒柜
- 不工作
- 不通电

## Flow

```mermaid
flowchart TD
  start["不工作"]
  n001{"不通电：询问厨房其他电器是否通电"}
  n002["厨房插座没有电：联系物业或电工进行电路检查"]
  n003["厨房其他插座有电：源 PPT 指向工程师上门检查"]
  n004["通电不工作：检查餐具是否放到位、门是否关到位"]
  n005["重新关门可以工作：建议观察使用"]
  n006{"重新关门仍不能工作：源 PPT 存在门结构损坏 DC"}
  n007["显示异常时跳转显示异常故障树"]
  r001["结果：unknown"]
  start --> n001
  n001 --> n002
  n002 --> n003
  n003 --> n004
  n004 --> n005
  n005 --> n006
  n006 --> n007
  n007 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | unknown | 111100000000, 160100X36000 | false |

## Source Trace

- Source slide: Slides 3-4
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_消毒柜故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-02/disinfection-cabinet-skill-pack-v1/skills/disinfection-cabinet-not-working.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
