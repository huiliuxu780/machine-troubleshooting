---
name: microwave-oven-display-error
description: Use when diagnosing or routing 微波烤箱 - 显示异常 from the enterprise troubleshooting source flow.
entry_keywords: ["微波烤箱", "显示异常", "显示异常", "故障代码", "E代码", "E 代码", "异常显示", "显示"]
---

# 微波烤箱 - 显示异常

## Source Scope

```yaml
source_batch: batch-03
source_file: zip-1/1/GGN_微波烤箱(炉)故障树_V1.0.pptx
extracted_text: source-ppts/extracted-text/zip-1_1_GGN_微波烤箱_炉_故障树_V1.0.md
source_slides: ["Slide 3", "Slide 12", "Slide 13", "Slide 2"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `微波烤箱` with symptoms matching `显示异常` or these source keywords: 显示异常, 故障代码, E代码, E 代码, 异常显示, 显示.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["111100000000", "11A200000000", "130000000000", "17E000000000"]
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
  type: branch
  source_slide: "Slide 3"
  text: "不加热"
  needs_source_confirmation: true
- node_id: n002
  type: action
  source_slide: "Slide 3"
  text: "跳转至显示代码"
  needs_source_confirmation: true
- node_id: n003
  type: branch
  source_slide: "Slide 3"
  text: "图标"
  needs_source_confirmation: true
- node_id: n004
  type: action
  source_slide: "Slide 3"
  text: "我为您安排工程师上门检查"
  needs_source_confirmation: true
- node_id: n005
  type: ask
  source_slide: "Slide 3"
  text: "您看一下显示屏有没有显示故障代码或图标？"
  needs_source_confirmation: true
- node_id: n006
  type: branch
  source_slide: "Slide 3"
  text: "不通电"
  needs_source_confirmation: true
- node_id: n007
  type: ask
  source_slide: "Slide 12"
  text: "请问机器操作面板上显示什么内容？"
  needs_source_confirmation: true
- node_id: n008
  type: branch
  source_slide: "Slide 12"
  text: "产品开启了演示模式"
  needs_source_confirmation: true
- node_id: n009
  type: branch
  source_slide: "Slide 12"
  text: "您可以长按童锁键解锁"
  needs_source_confirmation: true
- node_id: n010
  type: action
  source_slide: "Slide 12"
  text: "跳转到“显示"
  needs_source_confirmation: true
- node_id: n011
  type: ask
  source_slide: "Slide 13"
  text: "请问冰箱上显示什么"
  needs_source_confirmation: true
- node_id: n012
  type: branch
  source_slide: "Slide 13"
  text: "开头的代码"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 微波烤箱 问题"] --> B["路由命中：显示异常"]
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
  target_skill: microwave-oven-display-error
  device_type: 微波烤箱
  issue_type: 显示异常
  dc_code: null
  action_type: dispatch
  video_required: true
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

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
- 食物不熟
- 烤焦
- 蒸汽问题
- 门玻璃夹层有蒸汽
- 蒸汽少
- 不出蒸汽
- 盖板关不上

### Slide 12
- 显示代码
- 图标
- 请问机器操作面板上显示什么内容？
- 产品开启了演示模式
- 演示模式仅用于展示目的。电器在演示模式下 不会加热，但所有其他功能都可用。 激活
- "
- 关
- "
- 以进入正常模式。该设置仅限在电 器连接后的头
- 3
- 分钟内可进行
- 您可以长按童锁键解锁
- 跳转到“显示
- E
- 开头的故障代码”
- 其它显示
- 显示童锁
- 视频：无需
- 视频：无需
- 130000000000
- Display, audible signal problem
- 显示屏
- 有声音的信号问题
- 演示模式

### Slide 13
- 显示
- E
- 开头的故障代码
- 请问冰箱上显示什么
- E
- 开头的代码
- 17E000000000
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
