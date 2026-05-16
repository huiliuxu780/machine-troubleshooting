---
name: home-connect-consultation-app-account-flow
device_type: 晶御智能咨询
issue_type: APP下载/账号
source_batch: batch-06
source_file: zip-new-folder/新建文件夹/17-晶御智能咨询故障树.pptx
needs_source_confirmation: true
entry_keywords:
  - "晶御智能咨询"
  - "APP下载/账号"
  - "APP"
  - "下载"
  - "账号"
  - "注册"
  - "登录"
---

# 晶御智能咨询 - APP下载/账号

## Trigger Keywords

- 晶御智能咨询
- APP下载/账号
- APP
- 下载
- 账号
- 注册
- 登录

## Flow

```mermaid
flowchart TD
  start["APP下载/账号"]
  n001{"注册登录"}
  n002["电话结束，生成信息咨询"]
  n003{"注册登录成功"}
  n004["建议通过微信晶御智能小程序，点击授权手机号即可一键注册"]
  n005{"点击没反应"}
  n006["跳转页面打不开"]
  n007{"换个手机试"}
  n008{"不接受"}
  n009["无法解决，生成"]
  n010{"无法连接"}
  n011["结束通话，生成信息咨询"]
  n012["建议通过小程序连接试试，小程序页面提示相对更丰富，连接也更容易一些。我这里有一段操作视频，稍后通过短信的方式发送到手机上，点开…"]
  r001["结果：unknown"]
  start --> n001
  n001 -->|注册登录| n002
  n002 --> n003
  n003 -->|注册登录成功| n004
  n004 --> n005
  n005 -->|点击没反应| n006
  n006 --> n007
  n007 -->|换个手机试| n008
  n008 -->|不接受| n009
  n009 --> n010
  n010 -->|无法连接| n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | unknown | H20200000000 | true |

## Source Trace

- Source slide: Slide 6, Slide 7, Slide 8, Slide 9
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_17-晶御智能咨询故障树.md`
- Original generated skill: `machine-troubleshooting-skills/batch-06/home-connect-consultation-skill-pack-v1/skills/home-connect-consultation-app-account.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
