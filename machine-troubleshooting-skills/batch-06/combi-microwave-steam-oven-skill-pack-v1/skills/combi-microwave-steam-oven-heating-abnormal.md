---
name: combi-microwave-steam-oven-heating-abnormal
description: Use when diagnosing or routing 微蒸烤三合一 - 加热异常 from the enterprise troubleshooting source flow.
entry_keywords: ["微蒸烤三合一", "加热异常", "加热异常", "不加热", "加热慢", "加热过度", "加热不均"]
---

# 微蒸烤三合一 - 加热异常

## Source Scope

```yaml
source_batch: batch-06
source_file: zip-new-folder/新建文件夹/16-微蒸烤（三合一）故障树_V_1.0.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_16-微蒸烤_三合一_故障树_V_1.0.md
source_slides: ["Slide 2", "Slide 3", "Slide 4", "Slide 5"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `微蒸烤三合一` with symptoms matching `加热异常` or these source keywords: 加热异常, 不加热, 加热慢, 加热过度, 加热不均.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["111100000000", "A30A00000000", "A30CN4000000", "C11000000370", "C11100000000", "C31000000000"]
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
  type: branch
  source_slide: "Slide 2"
  text: "不通电"
  needs_source_confirmation: true
- node_id: n002
  type: action
  source_slide: "Slide 2"
  text: "我为您安排工程师上门检查"
  needs_source_confirmation: true
- node_id: n003
  type: action
  source_slide: "Slide 2"
  text: "建议您联系专业电工检查家里电路"
  needs_source_confirmation: true
- node_id: n004
  type: ask
  source_slide: "Slide 2"
  text: "请您检查家中其它电源插座是否有电？"
  needs_source_confirmation: true
- node_id: n005
  type: branch
  source_slide: "Slide 2"
  text: "插座没有电"
  needs_source_confirmation: true
- node_id: n006
  type: ask
  source_slide: "Slide 2"
  text: "请问是第一次使用吗？"
  needs_source_confirmation: true
- node_id: n007
  type: branch
  source_slide: "Slide 3"
  text: "不加热"
  needs_source_confirmation: true
- node_id: n008
  type: action
  source_slide: "Slide 3"
  text: "跳转至显示代码"
  needs_source_confirmation: true
- node_id: n009
  type: ask
  source_slide: "Slide 3"
  text: "您看下显示屏有没有显示"
  needs_source_confirmation: true
- node_id: n010
  type: branch
  source_slide: "Slide 3"
  text: "00:40"
  needs_source_confirmation: true
- node_id: n011
  type: ask
  source_slide: "Slide 3"
  text: "？"
  needs_source_confirmation: true
- node_id: n012
  type: ask
  source_slide: "Slide 3"
  text: "您看一下显示屏有没有显示故障代码或图标？"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 微蒸烤三合一 问题"] --> B["路由命中：加热异常"]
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
  target_skill: combi-microwave-steam-oven-heating-abnormal
  device_type: 微蒸烤三合一
  issue_type: 加热异常
  dc_code: null
  action_type: dispatch
  video_required: true
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

### Slide 2
- 微蒸烤（三合一）故障树
- Page 2
- 不通电
- 我为您安排工程师上门检查
- 建议您联系专业电工检查家里电路
- 请您检查家中其它电源插座是否有电？
- 插座没有电
- 插座有电
- Internal
- 不通电
- 通电
- 不工作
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

### Slide 3
- 微蒸烤（三合一）故障树
- Page 3
- 通电不工作
- -
- 不工作
- 不加热
- 跳转至显示代码
- 图标
- 您看下显示屏有没有显示
- 00:40
- ？
- 您看一下显示屏有没有显示故障代码或图标？
- Internal
- 不通电
- 通电
- 不工作
- 不工作
- 不加热
- 加热不足
- 中途停机
- 显示代码
- 图标
- 烹饪问题
- 食物不熟

### Slide 4
- 微蒸烤（三合一）故障树
- Page 5
- Internal
- 烹饪问题
- -
- 食物不熟
- 烤焦
- 优化版
- 请问您选择的加热功能是什么？
- 请问您烤的是什么食物？
- 蒸制功能
- 微波功能
- 机器只有上加热管工作，没有热风功能，不适合做糕点类食材。但可以配合微波功能做一些对上色没有要求的蛋糕
- 提醒
- 蒸馒头、包子建议使用自动程序，确保烹饪效果
- 您是否使用了金属餐具进行加热
- ？
