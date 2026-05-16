---
name: dishwasher-water-output
description: Use when diagnosing or routing 洗碗机 - 水路/出水问题 from the enterprise troubleshooting source flow.
entry_keywords: ["洗碗机", "水路/出水问题", "出水", "不出水", "水量", "水压", "进水", "排水"]
---

# 洗碗机 - 水路/出水问题

## Source Scope

```yaml
source_batch: batch-03
source_file: zip-1/1/GGN_洗碗机产品故障树_V1.0.pptx
extracted_text: source-ppts/extracted-text/zip-1_1_GGN_洗碗机产品故障树_V1.0.md
source_slides: ["Slide 14", "Slide 23", "Slide 2", "Slide 6"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `洗碗机` with symptoms matching `水路/出水问题` or these source keywords: 出水, 不出水, 水量, 水压, 进水, 排水.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["17E000000000", "A12200000000", "A122X6000000", "A122X7000000", "A122X8000000", "A122X9000000", "A23100000000", "A50000X81000", "A50100000000", "A501001A0000", "A501001Y7000", "A50100X36000", "A50100X69000", "A50100X81000"]
action_markers:
  acc_or_phone_resolution: true
  dispatch_or_onsite: true
  transfer_or_specialist: false
  video_required_or_mentioned: true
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
  source_slide: "Slide 14"
  text: "Page 15"
  needs_source_confirmation: true
- node_id: n002
  type: ask
  source_slide: "Slide 14"
  text: "请您查看显示屏上是否有"
  needs_source_confirmation: true
- node_id: n003
  type: ask
  source_slide: "Slide 14"
  text: "开头的代码或水龙头灯之类的图标显示？"
  needs_source_confirmation: true
- node_id: n004
  type: ask
  source_slide: "Slide 14"
  text: "请您检查一下内腔底部的过滤网及过滤网下方的循环仓中是否有大块残渣堵塞，食物残渣会导致洗碗机排水受阻，您可以将残留物先清理掉，然后长按"
  needs_source_confirmation: true
- node_id: n005
  type: branch
  source_slide: "Slide 14"
  text: "复位键后关门"
  needs_source_confirmation: true
- node_id: n006
  type: action
  source_slide: "Slide 14"
  text: "把机器内部的水排掉后再使用观察"
  needs_source_confirmation: true
- node_id: n007
  type: ask
  source_slide: "Slide 14"
  text: "请您看一下机器程序是否结束？"
  needs_source_confirmation: true
- node_id: n008
  type: action
  source_slide: "Slide 14"
  text: "机器程序还没有结束，内部是有水的，请您等程序结束再观察"
  needs_source_confirmation: true
- node_id: n009
  type: branch
  source_slide: "Slide 14"
  text: "3-4"
  needs_source_confirmation: true
- node_id: n010
  type: action
  source_slide: "Slide 14"
  text: "秒复位之后观察使用"
  needs_source_confirmation: true
- node_id: n011
  type: branch
  source_slide: "Slide 14"
  text: "排掉，然后再进水工作"
  needs_source_confirmation: true
- node_id: n012
  type: action
  source_slide: "Slide 14"
  text: "请您放心使用"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 洗碗机 问题"] --> B["路由命中：水路/出水问题"]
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
  target_skill: dishwasher-water-output
  device_type: 洗碗机
  issue_type: 水路/出水问题
  dc_code: null
  action_type: dispatch
  video_required: true
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

### Slide 14
- 不排水
- 机器内部有水
- Internal
- 洗碗机故障树
- Page 15
- 请您查看显示屏上是否有
- E
- 开头的代码或水龙头灯之类的图标显示？
- 请您检查一下内腔底部的过滤网及过滤网下方的循环仓中是否有大块残渣堵塞，食物残渣会导致洗碗机排水受阻，您可以将残留物先清理掉，然后长按
- 复位键后关门
- 把机器内部的水排掉后再使用观察
- 请您看一下机器程序是否结束？
- 机器程序还没有结束，内部是有水的，请您等程序结束再观察
- 长按开始
- 电源键
- 3-4
- 秒复位之后观察使用
- 新机出厂前
- 会进行
- 功能性
- 测试
- 所以机器内部会有水
- 您
- 可以在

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
- ACC
- E
- 代码
- 视频：无需
- 对应的
- E
- 代码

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
