---
name: dishwasher-button-problem
description: Use when diagnosing or routing 洗碗机 - 按键问题 from the enterprise troubleshooting source flow.
entry_keywords: ["洗碗机", "按键问题", "按键", "触摸", "面板"]
---

# 洗碗机 - 按键问题

## Source Scope

```yaml
source_batch: batch-03
source_file: zip-1/1/GGN_洗碗机产品故障树_V1.0.pptx
extracted_text: source-ppts/extracted-text/zip-1_1_GGN_洗碗机产品故障树_V1.0.md
source_slides: ["Slide 2", "Slide 19", "Slide 22", "Slide 3"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `洗碗机` with symptoms matching `按键问题` or these source keywords: 按键, 触摸, 面板.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["111100000000", "11A200000000", "11C100000000", "11F000000000", "15002W00000", "15002X000000", "1500H8000000", "1500R4000000", "16E100000000", "16E10011C000", "6902Y5000000", "693000000000"]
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
- path: "source-ppts/raw/zip-1/1/洗碗机故障代码(Exx).pdf"
  file_type: "pdf"
  parse_status: "parsed_basic_pdf_text"
  extracted_text: "source-ppts/extracted-references/zip-1_1_洗碗机故障代码_Exx_.md"
- path: "source-ppts/raw/zip-1/1/洗碗机故障代码(Exxx).pdf"
  file_type: "pdf"
  parse_status: "parsed_basic_pdf_text"
  extracted_text: "source-ppts/extracted-references/zip-1_1_洗碗机故障代码_Exxx_.md"
```

Reference files are linked for traceability. XLSX files and many PDFs have extracted Markdown under `source-ppts/extracted-references/`; PNG files may be metadata-only. Code meanings still require business validation before production use.

## Source-Derived Decision Nodes

```yaml
decision_nodes:
- node_id: n001
  type: branch
  source_slide: "Slide 19"
  text: "Internal"
  needs_source_confirmation: true
- node_id: n002
  type: ask
  source_slide: "Slide 19"
  text: "请您看一下机器面板上是否有油污或水渍，清洁后再重新尝试"
  needs_source_confirmation: true
- node_id: n003
  type: branch
  source_slide: "Slide 19"
  text: "操作不灵敏"
  needs_source_confirmation: true
- node_id: n004
  type: branch
  source_slide: "Slide 19"
  text: "无反应"
  needs_source_confirmation: true
- node_id: n005
  type: action
  source_slide: "Slide 19"
  text: "好的，请您在后期使用中要定期清洁操作面板，这样可以保证后期更好的操作机器"
  needs_source_confirmation: true
- node_id: n006
  type: ask
  source_slide: "Slide 19"
  text: "请问操作面板是完全没有反应，还是操作有反应但是不灵敏"
  needs_source_confirmation: true
- node_id: n007
  type: action
  source_slide: "Slide 19"
  text: "派工"
  needs_source_confirmation: true
- node_id: n008
  type: ask
  source_slide: "Slide 19"
  text: "请问您家机器操作出现了什么问题？"
  needs_source_confirmation: true
- node_id: n009
  type: branch
  source_slide: "Slide 19"
  text: "电话解决"
  needs_source_confirmation: true
- node_id: n010
  type: branch
  source_slide: "Slide 19"
  text: "程序无法切换"
  needs_source_confirmation: true
- node_id: n011
  type: action
  source_slide: "Slide 19"
  text: "机器已经开始运行了。前期可能是机器门未关好导致的。您后期可以继续使用，如果故障依旧出现，您可以再联系我们"
  needs_source_confirmation: true
- node_id: n012
  type: action
  source_slide: "Slide 22"
  text: "尼龙涂层），比如说刀叉等餐具将表面涂层磕碰磨损，可能会导致碗篮生锈。如果需要更换，我为您安排工程师上门更换"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 洗碗机 问题"] --> B["路由命中：按键问题"]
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
  target_skill: dishwasher-button-problem
  device_type: 洗碗机
  issue_type: 按键问题
  dc_code: null
  action_type: dispatch
  video_required: false
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

### Slide 2
- 洗碗机故障树
- Page 2
- 异常显示或图标
- 漏水
- 不工作（通电不工作
- 不通电
- 不烘干、烘干效果差
- 洗不干净：洗涤用品
- 食物残渣、油渍残留
- 洗不干净：白色粉状
- 颗粒状水垢残留
- 洗不干净：水渍
- 彩色条纹
- 洗不干净：餐具发黑
- 褪色
- 染色
- 洗不干净：玻璃杯有雾状
- 洗不干净：内部有泡沫
- 不进水
- 不排水
- 机器内有水
- 不加热
- 水是凉的
- 洗涤用品摆放错误

### Slide 19
- 操作面板问题（按键不灵敏
- 显示不全
- 洗碗机故障树
- Internal
- 显示不全
- 请您看一下机器面板上是否有油污或水渍，清洁后再重新尝试
- 操作不灵敏
- 无反应
- 好的，请您在后期使用中要定期清洁操作面板，这样可以保证后期更好的操作机器
- 已清洁，无效果
- 已清洁，有效
- 不灵敏
- 无反应
- 无
- CL
- 显示
- 请问操作面板是完全没有反应，还是操作有反应但是不灵敏
- ?
- 派工
- 派工
- Page 21
- 请问您家机器操作出现了什么问题？
- 电话解决
- 程序无法切换

### Slide 22
- 洗碗机故障树
- Page 23
- Internal
- 碗篮外层有保护涂层（材质：碳钢
- +
- 尼龙涂层），比如说刀叉等餐具将表面涂层磕碰磨损，可能会导致碗篮生锈。如果需要更换，我为您安排工程师上门更换
- 碗篮生锈
- 请问您家机器什么位置出现了生锈现象？
- 如果使用了强酸或者碱性的清洁剂，清洁剂残留，时间长了容易导致按钮或者周边可能生锈。建议每次清洁完后用干净抹布将残留的清洁剂擦拭干净。如果需要，我为您安排工程师上门
- 这可能是铰链处长时间受潮或有食物残渣未及时清理导致的。如果需要更换，我为您安排工程师上门
- 铰链生锈
- 生锈
- 16E100000000
- 16E100000000
- Rust on the
- basket
- Rust on the appliance
