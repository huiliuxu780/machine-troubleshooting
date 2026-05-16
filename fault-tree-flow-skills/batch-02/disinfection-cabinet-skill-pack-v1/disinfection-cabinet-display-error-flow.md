---
name: disinfection-cabinet-display-error-flow
device_type: 消毒柜
issue_type: 显示异常/E代码
source_batch: batch-02
source_file: source-ppts/raw/zip-new-folder/新建文件夹/消毒柜故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "显示异常/E代码"
  - "消毒柜"
  - "显示异常"
  - "E代码"
  - "报错"
---

# 消毒柜 - 显示异常/E代码

## Trigger Keywords

- 显示异常/E代码
- 消毒柜
- 显示异常
- E代码
- 报错

## Flow

```mermaid
flowchart TD
  start["显示异常/E代码"]
  n001{"询问显示屏具体显示"}
  n002{"`88:88/00:00`：这是时钟设定提醒，需按时钟键并用 `+/-` 调整到当前时间"}
  n003{"`00 / 88`：源 PPT 说明当前程序已结束或待机显示，通常正常"}
  n004{"显示钥匙图标：童锁，长按钥匙图标约 5 秒解锁"}
  n005{"显示箭头图标：预约功能，按住箭头按键 3 秒取消预约"}
  n006["黑屏且拉开门照明灯不亮：跳转“不通电”故障树"]
  r001["结果：unknown"]
  start --> n001
  n001 --> n002
  n002 --> n003
  n003 --> n004
  n004 --> n005
  n005 --> n006
  n006 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | unknown | 13X600000000, 160100X01000 | false |

## Source Trace

- Source slide: Slide 10
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_消毒柜故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-02/disinfection-cabinet-skill-pack-v1/skills/disinfection-cabinet-display-error.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
