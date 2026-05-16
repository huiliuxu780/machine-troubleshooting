---
name: dishwasher-water-leak
description: Use when diagnosing or routing 洗碗机 - 漏水 from the enterprise troubleshooting source flow.
entry_keywords: ["洗碗机", "漏水", "漏水", "积水", "冷凝水"]
---

# 洗碗机 - 漏水

## Source Scope

```yaml
source_batch: batch-03
source_file: zip-1/1/GGN_洗碗机产品故障树_V1.0.pptx
extracted_text: source-ppts/extracted-text/zip-1_1_GGN_洗碗机产品故障树_V1.0.md
source_slides: ["Slide 2", "Slide 6", "Slide 23", "Slide 7"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `洗碗机` with symptoms matching `漏水` or these source keywords: 漏水, 积水, 冷凝水.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["17E000000000", "A11000000000", "A23100000000", "A233C4000000", "A50000X81000", "A50100000000", "A501001A0000", "A501001Y7000", "A50100X36000", "A50100X69000", "A50100X81000"]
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
  type: ask
  source_slide: "Slide 6"
  text: "请问您看见什么地方发生的漏水？"
  needs_source_confirmation: true
- node_id: n002
  type: action
  source_slide: "Slide 6"
  text: "建议您联系物业或找专业的管道疏通人员上门处理"
  needs_source_confirmation: true
- node_id: n003
  type: action
  source_slide: "Slide 6"
  text: "建议您先"
  needs_source_confirmation: true
- node_id: n004
  type: ask
  source_slide: "Slide 6"
  text: "然后再打开水龙头看一下还漏不漏"
  needs_source_confirmation: true
- node_id: n005
  type: branch
  source_slide: "Slide 6"
  text: "水龙头与墙体连接处"
  needs_source_confirmation: true
- node_id: n006
  type: ask
  source_slide: "Slide 6"
  text: "您可以检查一下下水管有没有堵塞？"
  needs_source_confirmation: true
- node_id: n007
  type: branch
  source_slide: "Slide 6"
  text: "下水堵塞"
  needs_source_confirmation: true
- node_id: n008
  type: branch
  source_slide: "Slide 6"
  text: "门体、门缝漏水"
  needs_source_confirmation: true
- node_id: n009
  type: action
  source_slide: "Slide 6"
  text: "派工"
  needs_source_confirmation: true
- node_id: n010
  type: ask
  source_slide: "Slide 6"
  text: "可用干纸巾擦一下进水管和水龙头连接处检查是否漏水"
  needs_source_confirmation: true
- node_id: n011
  type: branch
  source_slide: "Slide 6"
  text: "已拧紧，仍然漏水"
  needs_source_confirmation: true
- node_id: n012
  type: branch
  source_slide: "Slide 6"
  text: "水龙头和进水管连接处漏水"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 洗碗机 问题"] --> B["路由命中：漏水"]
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
  target_skill: dishwasher-water-leak
  device_type: 洗碗机
  issue_type: 漏水
  dc_code: null
  action_type: dispatch
  video_required: true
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

### Slide 6
- 漏水
- 洗碗机故障树
- Page 4
- Internal
- 请问您看见什么地方发生的漏水？
- 建议您联系物业或找专业的管道疏通人员上门处理
- 建议您先
- 关闭水龙头，顺时针
- 将
- 进水管
- 紧固一下
- 然后再打开水龙头看一下还漏不漏
- 水龙头与墙体连接处
- 下水未堵塞
- 不方便操作
- 不清楚漏水位置
- 可能是
- 下水管
- 堵塞了
- 您可以检查一下下水管有没有堵塞？
- 下水堵塞
- 门体、门缝漏水
- 派工
- 橱柜里面有水

### Slide 23
- Page 13
- 显示
- E
- 开头的故障代码
- 请问冰箱上显示什么
- E
- 开头的代码
- 17e000000000
- Error
- code
- error
- display
- signal
- 对应的
- E
- 代码含义
- 派工
