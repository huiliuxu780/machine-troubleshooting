---
name: home-connect-consultation-pairing-connection-flow
device_type: 晶御智能咨询
issue_type: 配对/连接问题
source_batch: batch-06
source_file: zip-new-folder/新建文件夹/17-晶御智能咨询故障树.pptx
needs_source_confirmation: true
entry_keywords:
  - "晶御智能咨询"
  - "配对/连接问题"
  - "配对"
  - "连接"
  - "联网"
  - "wifi"
  - "WiFi"
---

# 晶御智能咨询 - 配对/连接问题

## Trigger Keywords

- 晶御智能咨询
- 配对/连接问题
- 配对
- 连接
- 联网
- wifi
- WiFi

## Flow

```mermaid
flowchart TD
  start["配对/连接问题"]
  n001{"是否有错误代码显示？"}
  n002{"根据表格内容指导"}
  n003{"家路由器是只广播一个"}
  n004{"wifi"}
  n005{"信号还是有前面几个字符一样的两个信号？（一个是混频网络，同时"}
  n006{"2.4G"}
  n007{"家"}
  n008{"WIFI”"}
  n009{"名称是不是有中文或特殊符号？"}
  n010{"家电网络要求：通过"}
  n011{"确认"}
  n012{"支持"}
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 -->|根据表格内容指导| n003
  n003 --> n004
  n004 -->|wifi| n005
  n005 --> n006
  n006 -->|2.4G| n007
  n007 --> n008
  n008 -->|WIFI”| n009
  n009 --> n010
  n010 -->|家电网络要求：通过| n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | H10100000000, H20200000000 | true |

## Source Trace

- Source slide: Slide 10, Slide 11, Slide 8, Slide 6
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_17-晶御智能咨询故障树.md`
- Original generated skill: `machine-troubleshooting-skills/batch-06/home-connect-consultation-skill-pack-v1/skills/home-connect-consultation-pairing-connection.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
