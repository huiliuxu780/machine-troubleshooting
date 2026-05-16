---
name: refrigeration-product-no-cooling
description: Use when diagnosing or routing 制冷产品 - 不制冷 from the enterprise troubleshooting source flow.
entry_keywords: ["制冷产品", "不制冷", "不制冷", "制冷差", "冷藏", "冷冻", "保鲜"]
---

# 制冷产品 - 不制冷

## Source Scope

```yaml
source_batch: batch-03
source_file: zip-1/1/GGN_制冷产品故障树_V1.1.pptx
extracted_text: source-ppts/extracted-text/zip-1_1_GGN_制冷产品故障树_V1.1.md
source_slides: ["Slide 3", "Slide 9", "Slide 18", "Slide 13"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `制冷产品` with symptoms matching `不制冷` or these source keywords: 不制冷, 制冷差, 冷藏, 冷冻, 保鲜.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["111100000000", "126000000000", "1260001XZ000", "126100000000", "126200000000", "160100X51000", "160100X84000", "160100X89000", "160100X95000", "17O700000000", "A12200000000", "A50100000000", "B21100000000", "B42000000000", "B428001ZI000"]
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
  source_slide: "Slide 3"
  text: "请问冰箱是一直保持通电的状态吗？比如说有没有停过电、门有没有关好之类"
  needs_source_confirmation: true
- node_id: n002
  type: ask
  source_slide: "Slide 3"
  text: "请问是所有间室"
  needs_source_confirmation: true
- node_id: n003
  type: branch
  source_slide: "Slide 3"
  text: "冷藏室"
  needs_source_confirmation: true
- node_id: n004
  type: ask
  source_slide: "Slide 3"
  text: "保鲜室不制冷？"
  needs_source_confirmation: true
- node_id: n005
  type: ask
  source_slide: "Slide 3"
  text: "什么食物融化？有没有雪糕？"
  needs_source_confirmation: true
- node_id: n006
  type: branch
  source_slide: "Slide 3"
  text: "电磁阀、变频模块"
  needs_source_confirmation: true
- node_id: n007
  type: branch
  source_slide: "Slide 3"
  text: "断电"
  needs_source_confirmation: true
- node_id: n008
  type: action
  source_slide: "Slide 3"
  text: "分钟后重启，派工"
  needs_source_confirmation: true
- node_id: n009
  type: action
  source_slide: "Slide 3"
  text: "建议您将冰箱门关好，也可以把速冻功能打开，观察"
  needs_source_confirmation: true
- node_id: n010
  type: ask
  source_slide: "Slide 3"
  text: "小时，看一下冰箱温度能不能降下来"
  needs_source_confirmation: true
- node_id: n011
  type: branch
  source_slide: "Slide 3"
  text: "接受"
  needs_source_confirmation: true
- node_id: n012
  type: branch
  source_slide: "Slide 3"
  text: "ACC"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 制冷产品 问题"] --> B["路由命中：不制冷"]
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
  target_skill: refrigeration-product-no-cooling
  device_type: 制冷产品
  issue_type: 不制冷
  dc_code: null
  action_type: dispatch
  video_required: true
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

### Slide 3
- 不制冷（通电
- 冷藏
- 冷藏和保鲜室同时不制冷
- 保鲜室不制冷
- 整个冰箱
- 酒柜都不制冷
- 冷冻室不制冷
- 请问冰箱是一直保持通电的状态吗？比如说有没有停过电、门有没有关好之类
- 请问是所有间室
- 冷藏室
- 冷冻室
- 保鲜室不制冷？
- 1260001XZ000
- Inadequate cooling performance, all compartments
- 整个冰箱不制冷
- 126000000000
- Temperature too high / no cooling
- 不制冷
- 126200000000
- Inadequate cooling performance, freezer compartment
- 冷冻不制冷
- 什么食物融化？有没有雪糕？
- 电磁阀、变频模块
- 双压机款：压缩机

### Slide 9
- 多冰箱故障树
- _1.0
- Page 14
- 漏水
- 冷藏室
- 零度保鲜有水溢出
- 不确定漏水位置、底部有水
- 冷冻室有水溢出
- 跳转
- “积水”
- 有无食物融化？或变软？
- 请问能看出是哪个位置漏出来的吗？
- 已融化、变软
- 未融化、变软
- 请检查是否是冰箱以外有漏水点
- ACC
- 客户不接受
- 客户接受
- ACC
- 未停过电
- 建议您检查一下会不会是周围其他设备漏水
- 视频：无需
- 视频：无需
- A50100000000

### Slide 18
- Page 10
- 食物损坏
- 请问是冰箱哪个部位的食物损坏了呢？
- 蔬菜类
- 青椒
- 青椒建议
- 7-8
- 度，但不宜久存，冰箱中存放久了，会出现冻伤
- 黄瓜
- 黄瓜建议
- 10-12
- 度，在冰箱中存放久了，会出现冻伤，黄瓜还会长毛发粘
- 茄子
- 建议温度
- 7-10
- 度，不宜久存
- 西红柿
