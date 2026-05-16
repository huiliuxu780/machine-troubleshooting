---
name: home-connect-consultation-notification-flow
device_type: 晶御智能咨询
issue_type: 通知问题
source_batch: batch-06
source_file: zip-new-folder/新建文件夹/17-晶御智能咨询故障树.pptx
needs_source_confirmation: true
entry_keywords:
  - "晶御智能咨询"
  - "通知问题"
  - "通知"
  - "推送"
---

# 晶御智能咨询 - 通知问题

## Trigger Keywords

- 晶御智能咨询
- 通知问题
- 通知
- 推送

## Flow

```mermaid
flowchart TD
  start["通知问题"]
  n001{"机器有没有联网配对？"}
  n002{"机器上的远程按键是否打开？（小"}
  n003{"wifi"}
  n004{"洗碗机有远程按键"}
  n005["先将家电连接，然后再试试"]
  n006{"未连接"}
  n007["开启机器上的远程启动按键，然后再打开小程序"]
  n008["不亮：说明家电并不在线，建议重新开关机，等到"]
  n009{"秒左右看看是否可以恢复"}
  n010{"重置家电重新配对"}
  n011{"小程序"}
  n012{"家电不在线，刷新下小程序页面看看状态有没有变化。（刷新方法：按住页面往下拖拽"}
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 --> n003
  n003 -->|wifi| n004
  n004 -->|洗碗机有远程按键| n005
  n005 --> n006
  n006 -->|未连接| n007
  n007 --> n008
  n008 --> n009
  n009 --> n010
  n010 -->|重置家电重新配对| n011
  n011 -->|小程序| n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | H10100000000 | false |

## Source Trace

- Source slide: Slide 11, Slide 14, Slide 6, Slide 7
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_17-晶御智能咨询故障树.md`
- Original generated skill: `machine-troubleshooting-skills/batch-06/home-connect-consultation-skill-pack-v1/skills/home-connect-consultation-notification.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
