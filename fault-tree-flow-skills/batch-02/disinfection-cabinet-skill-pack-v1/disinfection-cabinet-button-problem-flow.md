---
name: disinfection-cabinet-button-problem-flow
device_type: 消毒柜
issue_type: 按键不响应
source_batch: batch-02
source_file: source-ppts/raw/zip-new-folder/新建文件夹/消毒柜故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "按键不响应"
  - "消毒柜"
  - "按键"
  - "不响应"
  - "触控"
---

# 消毒柜 - 按键不响应

## Trigger Keywords

- 按键不响应
- 消毒柜
- 按键
- 不响应
- 触控

## Flow

```mermaid
flowchart TD
  start["按键不响应"]
  n001{"询问操作按键时是否能听到按键音"}
  n002["无按键音/所有按键没有反应：检查按键面板是否有水渍或脏物，用干抹布擦干净后再试"]
  n003{"有按键音/按键不灵敏：确认显示屏是否有童锁显示"}
  n004{"童锁开启：长按钥匙图标约 5 秒解锁"}
  n005["清洁无效或未开启童锁仍异常时，源 PPT 指向工程师上门检查"]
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
| r001 | unknown | 1500H8000000 | false |

## Source Trace

- Source slide: Slide 9
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_消毒柜故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-02/disinfection-cabinet-skill-pack-v1/skills/disinfection-cabinet-button-problem.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
