---
name: steam-oven-button-problem
description: Use when diagnosing or routing 蒸箱 - 按键问题 from the enterprise troubleshooting source flow.
entry_keywords: ["蒸箱", "按键问题", "按键", "触摸", "面板"]
---

# 蒸箱 - 按键问题

## Source Scope

```yaml
source_batch: batch-05
source_file: zip-new-folder/新建文件夹/09-蒸箱故障树_V1.0.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_09-蒸箱故障树_V1.0.md
source_slides: ["Slide 4", "Slide 12", "Slide 2", "Slide 3"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `蒸箱` with symptoms matching `按键问题` or these source keywords: 按键, 触摸, 面板.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["111100000000", "11A200000000", "130000000000", "17E000000000", "17E00000000C", "17E0000000F8", "17E000000E11", "17E000000Y06", "17E000000Y29", "17E000000Y39"]
action_markers:
  acc_or_phone_resolution: false
  dispatch_or_onsite: true
  transfer_or_specialist: false
  video_required_or_mentioned: true
  user_acceptance_branch: false
```

## Reference Files

```yaml
reference_files:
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
  source_slide: "Slide 4"
  text: "请问"
  needs_source_confirmation: true
- node_id: n002
  type: ask
  source_slide: "Slide 4"
  text: "显示屏或机器操作面板上显示什么内容？"
  needs_source_confirmation: true
- node_id: n003
  type: action
  source_slide: "Slide 4"
  text: "可能是长时间按住按键或按键被卡住，建议您断电后重新通电"
  needs_source_confirmation: true
- node_id: n004
  type: action
  source_slide: "Slide 4"
  text: "机器需要设置北京时间后才能工作。建议您设置后再观察"
  needs_source_confirmation: true
- node_id: n005
  type: branch
  source_slide: "Slide 4"
  text: "提醒除垢或除垢未完"
  needs_source_confirmation: true
- node_id: n006
  type: action
  source_slide: "Slide 4"
  text: "成，机器无法工作。建议"
  needs_source_confirmation: true
- node_id: n007
  type: branch
  source_slide: "Slide 4"
  text: "水快、蒸制时进水不止"
  needs_source_confirmation: true
- node_id: n008
  type: action
  source_slide: "Slide 4"
  text: "跳转到“显示"
  needs_source_confirmation: true
- node_id: n009
  type: ask
  source_slide: "Slide 12"
  text: "部分型号，关机时童锁不亮，可以按下电源键确认是否开启了童锁"
  needs_source_confirmation: true
- node_id: n010
  type: branch
  source_slide: "Slide 12"
  text: "蒸箱解除童锁"
  needs_source_confirmation: true
- node_id: n011
  type: action
  source_slide: "Slide 12"
  text: "我为您安排技术员上门检查"
  needs_source_confirmation: true
- node_id: n012
  type: branch
  source_slide: "Slide 2"
  text: "按键无反应"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 蒸箱 问题"] --> B["路由命中：按键问题"]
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
  target_skill: steam-oven-button-problem
  device_type: 蒸箱
  issue_type: 按键问题
  dc_code: null
  action_type: dispatch
  video_required: true
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

### Slide 4
- 蒸箱故障树
- Page 4
- Internal
- 显示代码
- 图标
- 不通电
- 通电不工作
- 显示代码
- 图标
- 底部有水
- 漏水
- 时钟
- 北京时间 无显示
- 食物不熟
- 蒸汽问题
- 按键无反应
- 请问
- 显示屏或机器操作面板上显示什么内容？
- 可能是长时间按住按键或按键被卡住，建议您断电后重新通电
- 可能是误操作进入了“基本设置”模式
- 见下一页
- 这
- 表示开启了童锁功能，您可以长按童锁键解锁
- 这是提示需要进行除垢操作了，请尽快使用

### Slide 12
- 蒸箱故障树
- Page 9
- Internal
- 按键无反应
- 不通电
- 通电不工作
- 显示代码
- 图标
- 底部有水
- 漏水
- 时钟
- 北京时间 无显示
- 食物不熟
- 蒸汽问题
- 按键无反应
- 您
- 看面板上
- 的
- 钥匙
- 图标
- 是不是亮着的，如果是
- 的，我指导您
- 解除童锁就可以了
- 提醒

### Slide 2
- 蒸箱故障树
- Page 2
- 不通电
- 不通电
- 通电不工作
- 显示代码
- 图标
- 底部有水
- 漏水
- 时钟
- 北京时间 无显示
- 食物不熟
- 蒸汽问题
- 按键无反应
- 机器是正常的，建议您再观察使用
- 提醒
- 如用户询问为什么不显示北京时间？请解释：可能是开启了时钟隐藏功能。（待机状态下，部分蒸汽炉的时钟是可以被隐藏的，您可以参考说明书基础设置章节进行设置
