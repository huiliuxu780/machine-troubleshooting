---
name: refrigeration-product-door-problem
description: Use when diagnosing or routing 制冷产品 - 门问题 from the enterprise troubleshooting source flow.
entry_keywords: ["制冷产品", "门问题", "门打不开", "门关不上", "门关不严", "门体", "门"]
---

# 制冷产品 - 门问题

## Source Scope

```yaml
source_batch: batch-03
source_file: zip-1/1/GGN_制冷产品故障树_V1.1.pptx
extracted_text: source-ppts/extracted-text/zip-1_1_GGN_制冷产品故障树_V1.1.md
source_slides: ["Slide 14", "Slide 15", "Slide 2", "Slide 3"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `制冷产品` with symptoms matching `门问题` or these source keywords: 门打不开, 门关不上, 门关不严, 门体, 门.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["111100000000", "11A200000000", "126000000000", "1260001XZ000", "126100000000", "126200000000", "160100XA1000", "160100XA2000", "160100XA3000", "690200000000", "69020011B000", "69020011C000", "690200X35000", "694200000000", "B21100000000"]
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
  source_slide: "Slide 14"
  text: "请问是哪扇门关不严？"
  needs_source_confirmation: true
- node_id: n002
  type: ask
  source_slide: "Slide 14"
  text: "请问是无吸力"
  needs_source_confirmation: true
- node_id: n003
  type: ask
  source_slide: "Slide 14"
  text: "吸力不足还是门无法关到位或翻板无法自动开合？"
  needs_source_confirmation: true
- node_id: n004
  type: ask
  source_slide: "Slide 14"
  text: "吸力不足还是门无法关到位？"
  needs_source_confirmation: true
- node_id: n005
  type: branch
  source_slide: "Slide 14"
  text: "冷藏室"
  needs_source_confirmation: true
- node_id: n006
  type: ask
  source_slide: "Slide 14"
  text: "您可以检查封条是否有变形"
  needs_source_confirmation: true
- node_id: n007
  type: action
  source_slide: "Slide 14"
  text: "开裂的情况，如果没有，也可以清洁按压封条后再观察"
  needs_source_confirmation: true
- node_id: n008
  type: action
  source_slide: "Slide 14"
  text: "派工"
  needs_source_confirmation: true
- node_id: n009
  type: ask
  source_slide: "Slide 14"
  text: "您可以检查一下会不会由于食物太多，导致抽屉无法完全推到位？"
  needs_source_confirmation: true
- node_id: n010
  type: branch
  source_slide: "Slide 14"
  text: "抽屉已推到位"
  needs_source_confirmation: true
- node_id: n011
  type: branch
  source_slide: "Slide 15"
  text: "不接受"
  needs_source_confirmation: true
- node_id: n012
  type: ask
  source_slide: "Slide 15"
  text: "的产品，请检查冷藏室排水孔是否通畅，尝试疏通排水孔，见排水孔堵塞"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 制冷产品 问题"] --> B["路由命中：门问题"]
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
  target_skill: refrigeration-product-door-problem
  device_type: 制冷产品
  issue_type: 门问题
  dc_code: null
  action_type: dispatch
  video_required: true
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

### Slide 14
- 请问是哪扇门关不严？
- 请问是无吸力
- 吸力不足还是门无法关到位或翻板无法自动开合？
- 请问是无吸力
- 吸力不足还是门无法关到位？
- 请问是无吸力
- 吸力不足还是门无法关到位？
- 冷藏室
- 中间室
- 冷冻室
- 无吸力
- 吸力不足
- 门无法关到位
- 您可以检查封条是否有变形
- 开裂的情况，如果没有，也可以清洁按压封条后再观察
- 派工
- ACC
- 封条无变形开裂
- 已清洁按压无效
- 客户
- 接受
- 派工
- 封条变形开裂
- 您可以检查一下会不会由于食物太多，导致抽屉无法完全推到位？

### Slide 15
- 多冰箱故障树
- _1.0
- Page 18
- 门封紧（开门费力
- 这种现象主要是由于冰箱内部与外界产生了较大的压力差导致。等待一段时间，待内外压力平衡之后再开门，应该会有所缓解，或者您也可以在门封上
- 掰开一条缝隙
- 让外界空气进入后再开门
- 原理
- 开门使用冰箱时，热空会气进入，关门后冰箱内部温度降低，压力减弱， 门就被紧紧地压在箱体上了，这种现象容易出现在冷冻室。通常在环境温度高、关门
- 开门时间间隔很短的时候容易产生这种现象，这是正常的
- 不接受
- 派工
- ACC
- 接受
- 视频：无需
- 694200000000
- Door does not open properly
- 门打不开
- 694200000000
- Door does not open properly
- 门打不开
- 如果是
- RB282,RB289
- 的产品，请检查冷藏室排水孔是否通畅，尝试疏通排水孔，见排水孔堵塞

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
