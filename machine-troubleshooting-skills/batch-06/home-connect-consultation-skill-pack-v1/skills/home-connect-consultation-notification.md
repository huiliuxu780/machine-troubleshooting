---
name: home-connect-consultation-notification
description: Use when diagnosing or routing 晶御智能咨询 - 通知问题 from the enterprise troubleshooting source flow.
entry_keywords: ["晶御智能咨询", "通知问题", "通知", "推送"]
---

# 晶御智能咨询 - 通知问题

## Source Scope

```yaml
source_batch: batch-06
source_file: zip-new-folder/新建文件夹/17-晶御智能咨询故障树.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_17-晶御智能咨询故障树.md
source_slides: ["Slide 11", "Slide 14", "Slide 6", "Slide 7"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `晶御智能咨询` with symptoms matching `通知问题` or these source keywords: 通知, 推送.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["H10100000000"]
action_markers:
  acc_or_phone_resolution: false
  dispatch_or_onsite: true
  transfer_or_specialist: false
  video_required_or_mentioned: false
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
  source_slide: "Slide 11"
  text: "请问机器有没有联网配对？"
  needs_source_confirmation: true
- node_id: n002
  type: ask
  source_slide: "Slide 11"
  text: "请问机器上的远程按键是否打开？（小"
  needs_source_confirmation: true
- node_id: n003
  type: branch
  source_slide: "Slide 11"
  text: "wifi"
  needs_source_confirmation: true
- node_id: n004
  type: branch
  source_slide: "Slide 11"
  text: "洗碗机有远程按键"
  needs_source_confirmation: true
- node_id: n005
  type: action
  source_slide: "Slide 11"
  text: "请您先将家电连接，然后再试试"
  needs_source_confirmation: true
- node_id: n006
  type: branch
  source_slide: "Slide 11"
  text: "未连接"
  needs_source_confirmation: true
- node_id: n007
  type: action
  source_slide: "Slide 11"
  text: "请您开启机器上的远程启动按键，然后再打开小程序"
  needs_source_confirmation: true
- node_id: n008
  type: action
  source_slide: "Slide 11"
  text: "不亮：说明家电并不在线，建议重新开关机，等到"
  needs_source_confirmation: true
- node_id: n009
  type: ask
  source_slide: "Slide 11"
  text: "秒左右看看是否可以恢复"
  needs_source_confirmation: true
- node_id: n010
  type: branch
  source_slide: "Slide 11"
  text: "重置家电重新配对"
  needs_source_confirmation: true
- node_id: n011
  type: branch
  source_slide: "Slide 11"
  text: "小程序"
  needs_source_confirmation: true
- node_id: n012
  type: ask
  source_slide: "Slide 11"
  text: "家电不在线，请您刷新下小程序页面看看状态有没有变化。（刷新方法：按住页面往下拖拽"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 晶御智能咨询 问题"] --> B["路由命中：通知问题"]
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
  target_skill: home-connect-consultation-notification
  device_type: 晶御智能咨询
  issue_type: 通知问题
  dc_code: null
  action_type: dispatch
  video_required: false
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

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

### Slide 14
- Page 8
- Internal
- 软件固件升级
- 软件升级
- 仅有数显屏：家电上会显示
- UDP
- 点击开始按钮，会进入转圈，处在升级过程中。等待升级完成即可，过程大概
- 5
- 分钟以内
- 带有显示屏： 家电会显示“发现软件更新，您要现在安装吗？”，点击确认或者升级，就会进入升级过程中，等待升级完成即可，过程大概
- 5
- 分钟以内
- 或者进入设置菜单，进入
- HomeConnect
- 菜单，可以根据说明书选择软件更新菜单来手动操作升级
- 洗衣机，干衣机，洗干一体机
- 不影响功能使用，可以正常继续操作
- 失败
- 不同意
- 过一段时间系统会自动再次推送，等再次推送的时候再试一下
- 依然失败
- 生成
- TC
- 二线支持工单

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
