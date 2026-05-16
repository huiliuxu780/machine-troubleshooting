---
name: home-connect-consultation-app-account
description: Use when diagnosing or routing 晶御智能咨询 - APP下载/账号 from the enterprise troubleshooting source flow.
entry_keywords: ["晶御智能咨询", "APP下载/账号", "APP", "下载", "账号", "注册", "登录"]
---

# 晶御智能咨询 - APP下载/账号

## Source Scope

```yaml
source_batch: batch-06
source_file: zip-new-folder/新建文件夹/17-晶御智能咨询故障树.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_17-晶御智能咨询故障树.md
source_slides: ["Slide 6", "Slide 7", "Slide 8", "Slide 9"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `晶御智能咨询` with symptoms matching `APP下载/账号` or these source keywords: APP, 下载, 账号, 注册, 登录.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["H20200000000"]
action_markers:
  acc_or_phone_resolution: false
  dispatch_or_onsite: false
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
  type: branch
  source_slide: "Slide 6"
  text: "注册登录"
  needs_source_confirmation: true
- node_id: n002
  type: action
  source_slide: "Slide 6"
  text: "电话结束，生成信息咨询"
  needs_source_confirmation: true
- node_id: n003
  type: branch
  source_slide: "Slide 7"
  text: "注册登录成功"
  needs_source_confirmation: true
- node_id: n004
  type: action
  source_slide: "Slide 7"
  text: "建议您通过微信晶御智能小程序，点击授权手机号即可一键注册"
  needs_source_confirmation: true
- node_id: n005
  type: branch
  source_slide: "Slide 7"
  text: "点击没反应"
  needs_source_confirmation: true
- node_id: n006
  type: action
  source_slide: "Slide 7"
  text: "跳转页面打不开"
  needs_source_confirmation: true
- node_id: n007
  type: branch
  source_slide: "Slide 7"
  text: "换个手机试"
  needs_source_confirmation: true
- node_id: n008
  type: branch
  source_slide: "Slide 7"
  text: "不接受"
  needs_source_confirmation: true
- node_id: n009
  type: action
  source_slide: "Slide 7"
  text: "无法解决，生成"
  needs_source_confirmation: true
- node_id: n010
  type: branch
  source_slide: "Slide 8"
  text: "无法连接"
  needs_source_confirmation: true
- node_id: n011
  type: action
  source_slide: "Slide 8"
  text: "结束通话，生成信息咨询"
  needs_source_confirmation: true
- node_id: n012
  type: action
  source_slide: "Slide 8"
  text: "建议您通过小程序连接试试，小程序页面提示相对更丰富，连接也更容易一些。我这里有一段操作视频，稍后通过短信的方式发送到您手机上，您点开链接就可以看到视频，很方便呢"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 晶御智能咨询 问题"] --> B["路由命中：APP下载/账号"]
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
  target_skill: home-connect-consultation-app-account
  device_type: 晶御智能咨询
  issue_type: APP下载/账号
  dc_code: null
  action_type: unknown
  video_required: true
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

### Slide 6
- Internal
- APP
- 下载
- 您在应用市场中输入
- 晶御智能
- 就可以搜索到了
- 诊断代码
- 相关
- WIKI
- 链接
- 晶御智能微信小程序的获取和
- APP
- 的下载
- 您可以直接在微信小程序晶御智能授权手机号一键注册登录，也可以下载
- APP
- 注册登录
- 电话结束，生成信息咨询
- 接受小程序注册
- 接受下载
- APP
- APP
- 下载
- 账号注册登录
- 配对问题

### Slide 7
- Internal
- 账号注册登录
- 提醒
- 1
- 、相关
- wiki
- 链接
- 晶御智能注册
- 注册登录成功
- 建议您通过微信晶御智能小程序，点击授权手机号即可一键注册
- 用户使用
- APP
- 注册登录
- 点击
- APP
- 上登录，将打开登录注册页面
- 清理手机浏览器缓存
- 点击没反应
- 清理手机浏览器缓存
- 跳转页面打不开
- 输入手机号码，点击“获取验证码”
- 页面正常打开
- 换个手机试
- 电话结束，生成信息咨询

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
