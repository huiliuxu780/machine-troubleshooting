---
name: refrigerator-alarm-flow
device_type: 冰箱
issue_type: 报警
source_batch: batch-01
source_file: source-ppts/raw/zip-new-folder/新建文件夹/1.普通冰箱故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "冰箱"
  - "报警"
  - "蜂鸣"
  - "提示音"
---

# 冰箱 - 报警

## Trigger Keywords

- 冰箱
- 报警
- 蜂鸣
- 提示音

## Flow

```mermaid
flowchart TD
  start["报警"]
  n001{"先确认显示屏上“报警”字符是否亮起"}
  n002{"源 PPT 说明可能由内部温度升高引起，例如停过电或一次放入过多待冷却食物"}
  n003{"源 PPT 包含观察 2-3 小时、工程师上门、需要配件等分支；精确连接需视觉复核"}
  r001["结果：unknown"]
  start --> n001
  n001 --> n002
  n002 --> n003
  n003 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | unknown | null | false |

## Source Trace

- Source slide: Slide 7
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_1.普通冰箱故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-01/refrigerator-skill-pack-v1/skills/refrigerator-alarm.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
