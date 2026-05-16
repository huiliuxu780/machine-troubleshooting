---
name: home-connect-consultation-software-upgrade-flow
device_type: 晶御智能咨询
issue_type: 软件升级
source_batch: batch-06
source_file: zip-new-folder/新建文件夹/17-晶御智能咨询故障树.pptx
needs_source_confirmation: true
entry_keywords:
  - "晶御智能咨询"
  - "软件升级"
  - "软件"
  - "固件"
  - "升级"
---

# 晶御智能咨询 - 软件升级

## Trigger Keywords

- 晶御智能咨询
- 软件升级
- 软件
- 固件
- 升级

## Flow

```mermaid
flowchart TD
  start["软件升级"]
  n001{"UDP"}
  n002["点击开始按钮，会进入转圈，处在升级过程中。等待升级完成即可，过程大概"]
  n003{"带有显示屏： 家电会显示“发现软件更新，要现在安装吗？”，点击确认或者升级，就会进入升级过程中，等待升级完成即可，过程大概"}
  n004{"或者进入设置菜单，进入"}
  n005{"依然失败"}
  n006["生成"]
  n007{"需要提供用户配对这台家电的账号"}
  n008["可能存在派工换件的情况"]
  n009["建议中间不要断电，不建议同步操作家电其他功能"]
  n010{"注册登录"}
  n011["电话结束，生成信息咨询"]
  n012{"注册登录成功"}
  r001["结果：dispatch"]
  start --> n001
  n001 -->|UDP| n002
  n002 --> n003
  n003 --> n004
  n004 -->|或者进入设置菜单，进入| n005
  n005 -->|依然失败| n006
  n006 --> n007
  n007 -->|需要提供用户配对这台家电的账号| n008
  n008 --> n009
  n009 --> n010
  n010 -->|注册登录| n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | H20200000000 | true |

## Source Trace

- Source slide: Slide 14, Slide 6, Slide 7, Slide 8
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_17-晶御智能咨询故障树.md`
- Original generated skill: `machine-troubleshooting-skills/batch-06/home-connect-consultation-skill-pack-v1/skills/home-connect-consultation-software-upgrade.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
