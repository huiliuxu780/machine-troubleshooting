---
name: home-connect-consultation-pairing-connection
description: Use when diagnosing or routing 晶御智能咨询 - 配对/连接问题 from the enterprise troubleshooting source flow.
entry_keywords: ["晶御智能咨询", "配对/连接问题", "配对", "连接", "联网", "无法连接", "wifi", "WiFi"]
---

# 晶御智能咨询 - 配对/连接问题

## Source Scope

```yaml
source_batch: batch-06
source_file: zip-new-folder/新建文件夹/17-晶御智能咨询故障树.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_17-晶御智能咨询故障树.md
source_slides: ["Slide 10", "Slide 11", "Slide 8", "Slide 6"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `晶御智能咨询` with symptoms matching `配对/连接问题` or these source keywords: 配对, 连接, 联网, 无法连接, wifi, WiFi, 离线, 掉线.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["H10100000000", "H20200000000"]
action_markers:
  acc_or_phone_resolution: false
  dispatch_or_onsite: true
  transfer_or_specialist: false
  video_required_or_mentioned: true
  user_acceptance_branch: true
```

## Reference Files

```yaml
reference_files:
  []
```

Reference files are linked for traceability. XLSX files and many PDFs have extracted Markdown under `source-ppts/extracted-references/`; PNG files may be metadata-only. Code meanings still require business validation before production use.

## Source-Derived Decision Nodes

```yaml
decision_nodes:
- node_id: n001
  type: ask
  source_slide: "Slide 10"
  text: "请问是否有错误代码显示？"
  needs_source_confirmation: true
- node_id: n002
  type: branch
  source_slide: "Slide 10"
  text: "请根据表格内容指导"
  needs_source_confirmation: true
- node_id: n003
  type: ask
  source_slide: "Slide 10"
  text: "请问您家路由器是只广播一个"
  needs_source_confirmation: true
- node_id: n004
  type: branch
  source_slide: "Slide 10"
  text: "wifi"
  needs_source_confirmation: true
- node_id: n005
  type: ask
  source_slide: "Slide 10"
  text: "信号还是有前面几个字符一样的两个信号？（一个是混频网络，同时"
  needs_source_confirmation: true
- node_id: n006
  type: branch
  source_slide: "Slide 10"
  text: "2.4G"
  needs_source_confirmation: true
- node_id: n007
  type: ask
  source_slide: "Slide 10"
  text: "请问您家"
  needs_source_confirmation: true
- node_id: n008
  type: branch
  source_slide: "Slide 10"
  text: "WIFI”"
  needs_source_confirmation: true
- node_id: n009
  type: ask
  source_slide: "Slide 10"
  text: "名称是不是有中文或特殊符号？"
  needs_source_confirmation: true
- node_id: n010
  type: branch
  source_slide: "Slide 10"
  text: "家电网络要求：请通过"
  needs_source_confirmation: true
- node_id: n011
  type: ask
  source_slide: "Slide 10"
  text: "确认"
  needs_source_confirmation: true
- node_id: n012
  type: branch
  source_slide: "Slide 10"
  text: "支持"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 晶御智能咨询 问题"] --> B["路由命中：配对/连接问题"]
  B --> C["一次只确认一个源流程问题"]
  C --> D{"是否出现错误代码/报警/图标/灯显？"}
  D -->|是| E["记录代码或现象，优先匹配源 PPT 标记"]
  D -->|否| F["继续按源 PPT 低风险外部检查询问"]
  E --> G["输出 DC/ACC/派工/转接/观察动作"]
  F --> G
```

## Operating Rules

- 一次只问一个排障问题，等用户回答后再进入下一步。
- 不得编造源 PPT 未出现的 DC 代码、型号差异、视频编号或维修结论。
- 涉及用电、拆机、内部维修时，只能做外部低风险确认；用户要求拆机时转人工或派工。
- 因当前转换基于 PPT 文本抽取，分支几何未做视觉复核，执行时保留 `needs_source_confirmation: true`。

## Execution Output

```yaml
output:
  target_skill: home-connect-consultation-pairing-connection
  device_type: 晶御智能咨询
  issue_type: 配对/连接问题
  dc_code: null
  action_type: dispatch
  video_required: true
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

### Slide 10
- Internal
- 配对问题
- -APP
- 无法连接
- 提醒
- 相关
- wiki
- 链接
- 晶御智能故障代码
- 请问是否有错误代码显示？
- 请根据表格内容指导
- 或者错误码下方会有文案提示用户需要做什么操作
- 请问您家路由器是只广播一个
- wifi
- 信号还是有前面几个字符一样的两个信号？（一个是混频网络，同时
- 2.4G
- 和
- 5G
- 两个的是分开的，一个是
- 2.4G
- 的，一个是
- 5G
- 的
- 请问您家

### Slide 11
- Internal
- 无法远程控制
- 请问机器有没有联网配对？
- 请问机器上的远程按键是否打开？（小
- wifi
- 图标
- 提醒：目前只有部分洗衣机
- 干衣机
- 洗干一体机
- 洗碗机有远程按键
- 请您先将家电连接，然后再试试
- 已连接
- 未连接
- 请您开启机器上的远程启动按键，然后再打开小程序
- APP
- 进行远程操作
- 打开
- 未打开
- 提醒
- 相关
- wiki
- 链接
- 如何复位机器、复位
- APP

### Slide 8
- Internal
- 配对问题（首次连接、使用小程序无法连接、使用
- app
- 无法连接
- 结束通话，生成信息咨询
- 建议您通过小程序连接试试，小程序页面提示相对更丰富，连接也更容易一些。我这里有一段操作视频，稍后通过短信的方式发送到您手机上，您点开链接就可以看到视频，很方便呢
- 已经连接了
- Home Connect
- 网络，但是返回小程序，还是显示去连接
- 安卓手机：请您先关闭手机设置中的
- WLAN+/WLAN
- 助理，关闭安全检测，关闭移动数据之后再重新连接
- IOS
- 手机：建议重启手机
- 小程序页面无异常，但机器上提示
- err
- 一般出现在洗衣机，干衣机，洗干一体机上
