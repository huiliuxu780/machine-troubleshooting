---
name: refrigeration-product-button-problem
description: Use when diagnosing or routing 制冷产品 - 按键问题 from the enterprise troubleshooting source flow.
entry_keywords: ["制冷产品", "按键问题", "按键", "触摸", "面板"]
---

# 制冷产品 - 按键问题

## Source Scope

```yaml
source_batch: batch-03
source_file: zip-1/1/GGN_制冷产品故障树_V1.1.pptx
extracted_text: source-ppts/extracted-text/zip-1_1_GGN_制冷产品故障树_V1.1.md
source_slides: ["Slide 2", "Slide 22", "Slide 21", "Slide 5"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `制冷产品` with symptoms matching `按键问题` or these source keywords: 按键, 触摸, 面板.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["111100000000", "11A200000000", "126000000000", "131500000000", "1384V7000000", "160100X44000", "17X100000000", "B1A000000000", "B1X800000000", "B40500000000"]
action_markers:
  acc_or_phone_resolution: true
  dispatch_or_onsite: true
  transfer_or_specialist: false
  video_required_or_mentioned: true
  user_acceptance_branch: true
```

## Reference Files

```yaml
reference_files:
- path: "source-ppts/raw/zip-1/1/200系列嵌冰故障代码(在售).pdf"
  file_type: "pdf"
  parse_status: "parsed_basic_pdf_text"
  extracted_text: "source-ppts/extracted-references/zip-1_1_200系列嵌冰故障代码_在售_.md"
- path: "source-ppts/raw/zip-1/1/400系列嵌冰故障代码.pdf"
  file_type: "pdf"
  parse_status: "parsed_basic_pdf_text"
  extracted_text: "source-ppts/extracted-references/zip-1_1_400系列嵌冰故障代码.md"
```

Reference files are linked for traceability. XLSX files and many PDFs have extracted Markdown under `source-ppts/extracted-references/`; PNG files may be metadata-only. Code meanings still require business validation before production use.

## Source-Derived Decision Nodes

```yaml
decision_nodes:
- node_id: n001
  type: ask
  source_slide: "Slide 2"
  text: "操作面板上，您看下是否打开了"
  needs_source_confirmation: true
- node_id: n002
  type: branch
  source_slide: "Slide 2"
  text: "按下"
  needs_source_confirmation: true
- node_id: n003
  type: ask
  source_slide: "Slide 2"
  text: "您按下电源开关看一下能否通电"
  needs_source_confirmation: true
- node_id: n004
  type: ask
  source_slide: "Slide 2"
  text: "请问连接冰箱的电源插座有电吗？您可以用小电器（如吹风、给手机充电）检查一下"
  needs_source_confirmation: true
- node_id: n005
  type: branch
  source_slide: "Slide 2"
  text: "有电"
  needs_source_confirmation: true
- node_id: n006
  type: action
  source_slide: "Slide 2"
  text: "我为您安排工程师上门检查"
  needs_source_confirmation: true
- node_id: n007
  type: branch
  source_slide: "Slide 2"
  text: "不方便检查"
  needs_source_confirmation: true
- node_id: n008
  type: ask
  source_slide: "Slide 2"
  text: "您可以联系物业检查家里的电路是否正常"
  needs_source_confirmation: true
- node_id: n009
  type: action
  source_slide: "Slide 2"
  text: "派工"
  needs_source_confirmation: true
- node_id: n010
  type: branch
  source_slide: "Slide 22"
  text: "操作面板功能没有锁定"
  needs_source_confirmation: true
- node_id: n011
  type: action
  source_slide: "Slide 22"
  text: "请您检查一下水龙头"
  needs_source_confirmation: true
- node_id: n012
  type: ask
  source_slide: "Slide 22"
  text: "有没有打开？"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 制冷产品 问题"] --> B["路由命中：按键问题"]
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
  target_skill: refrigeration-product-button-problem
  device_type: 制冷产品
  issue_type: 按键问题
  dc_code: null
  action_type: dispatch
  video_required: true
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

### Slide 2
- 冰箱
- 酒柜有单独的电源开关（打开门，在产品操作面板底部
- 操作面板上，您看下是否打开了
- 按下
- 有电源开关，但是电源未打开
- 您按下电源开关看一下能否通电
- 111100000000
- No Power (display or illumination does not work
- 不通电，显示屏和照明灯都不亮
- ACC
- 视频：无需
- 通电
- 无总电源开关
- 有电源开关，按了没反应
- 请问连接冰箱的电源插座有电吗？您可以用小电器（如吹风、给手机充电）检查一下
- 有电
- 我为您安排工程师上门检查
- 需要配件
- 无电
- 不方便检查
- 您可以联系物业检查家里的电路是否正常
- ACC
- 派工
- 客户接受

### Slide 22
- 不停机
- 声音问题
- 不制冷
- 报警
- 结冰结霜
- 积水漏水
- 显示异常
- 照明灯不亮
- 按键问题
- 不制冰
- 水龙头开着
- 功能被锁定
- 童锁灯亮起
- 水龙头没有打开
- 操作面板功能没有锁定
- 请您检查一下水龙头
- 有没有打开？
- 建议您把水龙头打开再观察一段间
- 检查外置取冰口功能是否被锁定
- 您不用担心，只是出冰水功能被锁定了，我们指导您尝试解锁
- 我为您安排技术人员上门检查
- 需要配件
- B40500000000
- Water dispensing problem

### Slide 21
- 请问您是刚刚开始使用冰箱吗？
- 不是，一直在使用
- 请确认水龙头是否有水
- 是的，开机
- 12
- 小时以内
- 请问您制冰功能打开了吗？
- 打开了
- 请您确认一下水龙头是否已开启，屏幕上已显示，温度设置在
- -18
- 以下
- 因为冰箱首次制冰时间较长，请您等待
- 12
- 小时以上
- 开启
- 没有开启
- 不出冰
