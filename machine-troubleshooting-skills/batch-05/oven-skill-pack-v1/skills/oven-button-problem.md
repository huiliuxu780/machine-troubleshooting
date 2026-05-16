---
name: oven-button-problem
description: Use when diagnosing or routing 烤箱 - 按键问题 from the enterprise troubleshooting source flow.
entry_keywords: ["烤箱", "按键问题", "按键", "触摸", "面板"]
---

# 烤箱 - 按键问题

## Source Scope

```yaml
source_batch: batch-05
source_file: zip-new-folder/新建文件夹/10-烤箱故障树_V1.0.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_10-烤箱故障树_V1.0.md
source_slides: ["Slide 7", "Slide 8", "Slide 2", "Slide 3"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `烤箱` with symptoms matching `按键问题` or these source keywords: 按键, 触摸, 面板.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["11C100000000", "11C1000001", "11C1001713X", "130000000000", "17E000000000", "17F000000000", "A11000000000"]
action_markers:
  acc_or_phone_resolution: true
  dispatch_or_onsite: true
  transfer_or_specialist: false
  video_required_or_mentioned: false
  user_acceptance_branch: false
```

## Reference Files

```yaml
reference_files:
- path: "source-ppts/raw/zip-1/1/BM450xxx故障代码.pdf"
  file_type: "pdf"
  parse_status: "parsed_basic_pdf_text"
  extracted_text: "source-ppts/extracted-references/zip-1_1_BM450xxx故障代码.md"
- path: "source-ppts/raw/zip-1/1/BO210xxx故障代码.pdf"
  file_type: "pdf"
  parse_status: "parsed_basic_pdf_text"
  extracted_text: "source-ppts/extracted-references/zip-1_1_BO210xxx故障代码.md"
- path: "source-ppts/raw/zip-1/1/烤箱故障代码.pdf"
  file_type: "pdf"
  parse_status: "parsed_basic_pdf_text"
  extracted_text: "source-ppts/extracted-references/zip-1_1_烤箱故障代码.md"
- path: "source-ppts/raw/zip-1/1/蒸烤箱故障代码.pdf"
  file_type: "pdf"
  parse_status: "parsed_basic_pdf_text"
  extracted_text: "source-ppts/extracted-references/zip-1_1_蒸烤箱故障代码.md"
```

Reference files are linked for traceability. XLSX files and many PDFs have extracted Markdown under `source-ppts/extracted-references/`; PNG files may be metadata-only. Code meanings still require business validation before production use.

## Source-Derived Decision Nodes

```yaml
decision_nodes:
- node_id: n001
  type: ask
  source_slide: "Slide 7"
  text: "部分型号，关机时童锁不亮，可以按下电源键确认是否开启了童锁"
  needs_source_confirmation: true
- node_id: n002
  type: branch
  source_slide: "Slide 7"
  text: "烤箱解除童锁"
  needs_source_confirmation: true
- node_id: n003
  type: action
  source_slide: "Slide 7"
  text: "我为您安排技术员上门检查"
  needs_source_confirmation: true
- node_id: n004
  type: ask
  source_slide: "Slide 8"
  text: "请问显示屏或机器操作面板上显示什么内容？"
  needs_source_confirmation: true
- node_id: n005
  type: branch
  source_slide: "Slide 8"
  text: "信号"
  needs_source_confirmation: true
- node_id: n006
  type: action
  source_slide: "Slide 8"
  text: "跳转到“显示"
  needs_source_confirmation: true
- node_id: n007
  type: ask
  source_slide: "Slide 2"
  text: "使用加热功能跳闸吗？"
  needs_source_confirmation: true
- node_id: n008
  type: branch
  source_slide: "Slide 2"
  text: "trips"
  needs_source_confirmation: true
- node_id: n009
  type: action
  source_slide: "Slide 2"
  text: "派工"
  needs_source_confirmation: true
- node_id: n010
  type: action
  source_slide: "Slide 2"
  text: "建议"
  needs_source_confirmation: true
- node_id: n011
  type: ask
  source_slide: "Slide 2"
  text: "您联系物业检查家里的电路是否正常"
  needs_source_confirmation: true
- node_id: n012
  type: branch
  source_slide: "Slide 2"
  text: "ACC"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 烤箱 问题"] --> B["路由命中：按键问题"]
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
  target_skill: oven-button-problem
  device_type: 烤箱
  issue_type: 按键问题
  dc_code: null
  action_type: dispatch
  video_required: false
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

### Slide 7
- 烤箱故障树
- Page 7
- Internal
- 通电不加热
- 不通电
- 显示代码
- 图标
- 时钟
- 北京时间无
- 显示
- 食物不熟
- 过火
- 烤焦
- 按键无反应
- 按键无反应
- 口径：您看面板上
- 的
- 钥匙
- 图标
- 是不是亮着的，如果是的话
- 我指导您
- 解除童锁就可以了
- 提醒
- 部分型号，关机时童锁不亮，可以按下电源键确认是否开启了童锁

### Slide 8
- 烤箱故障树
- Page 4
- Internal
- 通电不加热
- 不通电
- 显示代码
- 图标
- 时钟
- 北京时间无
- 显示
- 食物不熟
- 过火
- 烤焦
- 按键无反应
- 显示代码
- 图标
- 请问显示屏或机器操作面板上显示什么内容？
- 可能是您长时间按住按键或按键被卡住导致
- 这是高温自清洁锁，高温自清洁运行时显示，自清洁结束且温度降到安全范围后熄灭
- 可能是您误操作进入了“基本设置”模式
- 如图
- 这是童锁功能被打开了，您可以长按童锁键解锁
- 断电后重新通电，需要设置北京时间
- 操作

### Slide 2
- 烤箱故障树
- Page 2
- Internal
- 通电不加热
- 不通电
- 显示代码
- 图标
- 时钟
- 北京时间无
- 显示
- 食物不熟
- 过火
- 烤焦
- 按键无反应
- 跳闸
- 使用加热功能跳闸吗？
- 否
