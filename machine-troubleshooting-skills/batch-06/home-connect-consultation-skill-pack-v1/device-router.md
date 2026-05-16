---
name: home-connect-consultation-router
description: Route 晶御智能咨询 user faults to source-derived child skills.
---

# 晶御智能咨询 Device Router

## Source

```yaml
source_batch: batch-06
source_file: zip-new-folder/新建文件夹/17-晶御智能咨询故障树.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_17-晶御智能咨询故障树.md
conversion_status: partial
```

## Routing Table

| User Signal | Source Keywords | Target Skill |
| --- | --- | --- |
| 显示异常 | 显示异常, 故障代码, E代码, E 代码, 异常显示, 显示 | `home-connect-consultation-display-error` |
| 配对/连接问题 | 配对, 连接, 联网, 无法连接, wifi, WiFi | `home-connect-consultation-pairing-connection` |
| 远程控制 | 远程控制, 无法远程 | `home-connect-consultation-remote-control` |
| 通知问题 | 通知, 推送 | `home-connect-consultation-notification` |
| 软件升级 | 软件, 固件, 升级 | `home-connect-consultation-software-upgrade` |
| APP下载/账号 | APP, 下载, 账号, 注册, 登录 | `home-connect-consultation-app-account` |
| 安装操作 | 安装, 拆卸, 操作指南 | `home-connect-consultation-installation-operation` |

## Fallback

If multiple symptoms are present, first collect the device model, visible error code, power/display state, and the user's highest-priority symptom. If the route is still ambiguous, set `needs_manual_triage: true`.
