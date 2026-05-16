---
name: microwave-oven-button-problem
description: Use when diagnosing or routing 微波烤箱 - 按键问题 from the enterprise troubleshooting source flow.
entry_keywords: ["微波烤箱", "按键问题", "按键", "触摸", "面板"]
---

# 微波烤箱 - 按键问题

## Source Scope

```yaml
source_batch: batch-03
source_file: zip-1/1/GGN_微波烤箱(炉)故障树_V1.0.pptx
extracted_text: source-ppts/extracted-text/zip-1_1_GGN_微波烤箱_炉_故障树_V1.0.md
source_slides: ["Slide 11", "Slide 2", "Slide 3", "Slide 4"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `微波烤箱` with symptoms matching `按键问题` or these source keywords: 按键, 触摸, 面板.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["111100000000", "11A200000000", "131500000320", "17F000000000"]
action_markers:
  acc_or_phone_resolution: false
  dispatch_or_onsite: true
  transfer_or_specialist: false
  video_required_or_mentioned: true
  user_acceptance_branch: true
```

## Reference Files

```yaml
reference_files:
- path: "source-ppts/raw/zip-1/1/BM220xxx故障代码xxx.pdf"
  file_type: "pdf"
  parse_status: "parsed_basic_pdf_text"
  extracted_text: "source-ppts/extracted-references/zip-1_1_BM220xxx故障代码xxx.md"
- path: "source-ppts/raw/zip-1/1/BM450xxx故障代码.pdf"
  file_type: "pdf"
  parse_status: "parsed_basic_pdf_text"
  extracted_text: "source-ppts/extracted-references/zip-1_1_BM450xxx故障代码.md"
- path: "source-ppts/raw/zip-1/1/BMP22xxx故障代码.pdf"
  file_type: "pdf"
  parse_status: "parsed_basic_pdf_text"
  extracted_text: "source-ppts/extracted-references/zip-1_1_BMP22xxx故障代码.md"
- path: "source-ppts/raw/zip-1/1/BMP25xxx故障代码.pdf"
  file_type: "pdf"
  parse_status: "parsed_basic_pdf_text"
  extracted_text: "source-ppts/extracted-references/zip-1_1_BMP25xxx故障代码.md"
```

Reference files are linked for traceability. XLSX files and many PDFs have extracted Markdown under `source-ppts/extracted-references/`; PNG files may be metadata-only. Code meanings still require business validation before production use.

## Source-Derived Decision Nodes

```yaml
decision_nodes:
- node_id: n001
  type: ask
  source_slide: "Slide 11"
  text: "您看下按键完全没反应还是部分没反应？"
  needs_source_confirmation: true
- node_id: n002
  type: ask
  source_slide: "Slide 11"
  text: "您看下显示屏有没有显示童锁？"
  needs_source_confirmation: true
- node_id: n003
  type: action
  source_slide: "Slide 11"
  text: "可能是按键表面有油污或水渍，建议您擦干净后再观察使用"
  needs_source_confirmation: true
- node_id: n004
  type: branch
  source_slide: "Slide 11"
  text: "部分没反应"
  needs_source_confirmation: true
- node_id: n005
  type: action
  source_slide: "Slide 11"
  text: "我为您安排工程师上门检查"
  needs_source_confirmation: true
- node_id: n006
  type: branch
  source_slide: "Slide 11"
  text: "您触摸童锁键"
  needs_source_confirmation: true
- node_id: n007
  type: action
  source_slide: "Slide 11"
  text: "秒，解锁后再观察使用"
  needs_source_confirmation: true
- node_id: n008
  type: action
  source_slide: "Slide 2"
  text: "建议您联系专业电工检查家里电路"
  needs_source_confirmation: true
- node_id: n009
  type: ask
  source_slide: "Slide 2"
  text: "请您检查家中其它电源插座是否有电？"
  needs_source_confirmation: true
- node_id: n010
  type: ask
  source_slide: "Slide 2"
  text: "用别的小电器插在微波炉的插座上，看是否有电"
  needs_source_confirmation: true
- node_id: n011
  type: branch
  source_slide: "Slide 2"
  text: "插座没有电"
  needs_source_confirmation: true
- node_id: n012
  type: branch
  source_slide: "Slide 3"
  text: "不加热"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 微波烤箱 问题"] --> B["路由命中：按键问题"]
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
  target_skill: microwave-oven-button-problem
  device_type: 微波烤箱
  issue_type: 按键问题
  dc_code: null
  action_type: dispatch
  video_required: true
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

### Slide 11
- 按键问题
- -
- 无反应
- 不灵敏
- 您看下按键完全没反应还是部分没反应？
- 您看下显示屏有没有显示童锁？
- 可能是按键表面有油污或水渍，建议您擦干净后再观察使用
- 完全没反应
- 部分没反应
- 我为您安排工程师上门检查
- 您触摸童锁键
- 6
- 秒，解锁后再观察使用
- 没有童锁
- 有童锁
- 视频：无需
- 视频：无需
- 17F000000000
- No button function
- 无按钮功能
- 17F000000000
- No button function
- 无按钮功能
- 我为您安排工程师上门检查

### Slide 2
- 不通电
- 我为您安排工程师上门检查
- 建议您联系专业电工检查家里电路
- 请您检查家中其它电源插座是否有电？
- 用别的小电器插在微波炉的插座上，看是否有电
- 插座没有电
- 插座有电
- 不方便检查
- 不通电
- 通电不工作
- 不工作
- 不加热
- 加热不足
- 中途停机
- 显示代码
- 图标
- 烹饪问题
- 食物不熟
- 烤焦
- 蒸汽问题
- 门玻璃夹层有蒸汽
- 蒸汽少
- 不出蒸汽
- 盖板关不上

### Slide 3
- 通电不工作
- -
- 不工作
- 不加热
- 跳转至显示代码
- 图标
- 我为您安排工程师上门检查
- 您看一下显示屏有没有显示故障代码或图标？
- 不通电
- 通电不工作
- 不工作
- 不加热
- 加热不足
- 中途停机
- 显示代码
- 图标
- 烹饪问题
