---
name: gas-hob-no-ignition
description: Use when diagnosing or routing 燃气灶 - 点不着火/点火困难 from the enterprise troubleshooting source flow.
entry_keywords: ["燃气灶", "点不着火/点火困难", "点不着火", "点火困难", "No ignition", "Ignition problem"]
---

# 燃气灶 - 点不着火/点火困难

## Source Scope

```yaml
source_batch: batch-04
source_file: zip-1/1/GGN_燃气灶故障树_V1.0.pptx
extracted_text: source-ppts/extracted-text/zip-1_1_GGN_燃气灶故障树_V1.0.md
source_slides: ["Slide 2", "Slide 3", "Slide 1", "Slide 4"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `燃气灶` with symptoms matching `点不着火/点火困难` or these source keywords: 点不着火, 点火困难, No ignition, Ignition problem.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["111100000000", "19000000000", "C2X100000000", "C2X120000000"]
action_markers:
  acc_or_phone_resolution: true
  dispatch_or_onsite: true
  transfer_or_specialist: false
  video_required_or_mentioned: false
  user_acceptance_branch: true
```

## Reference Files

```yaml
reference_files:
- path: "source-ppts/raw/zip-1/1/电磁灶故障代码.xlsx"
  file_type: "xlsx"
  parse_status: "parsed_xlsx_xml"
  extracted_text: "source-ppts/extracted-references/zip-1_1_电磁灶故障代码.md"
```

Reference files are linked for traceability. XLSX files and many PDFs have extracted Markdown under `source-ppts/extracted-references/`; PNG files may be metadata-only. Code meanings still require business validation before production use.

## Source-Derived Decision Nodes

```yaml
decision_nodes:
- node_id: n001
  type: ask
  source_slide: "Slide 2"
  text: "请问是点不着火，还是火能点着手一松就熄灭？"
  needs_source_confirmation: true
- node_id: n002
  type: ask
  source_slide: "Slide 2"
  text: "是两边灶头打不着火，还是一边打不着火？"
  needs_source_confirmation: true
- node_id: n003
  type: action
  source_slide: "Slide 2"
  text: "跳转至“保不住火”"
  needs_source_confirmation: true
- node_id: n004
  type: ask
  source_slide: "Slide 2"
  text: "啪啪”声和点火花吗？"
  needs_source_confirmation: true
- node_id: n005
  type: ask
  source_slide: "Slide 2"
  text: "能听到“啪啪”的声音吗？"
  needs_source_confirmation: true
- node_id: n006
  type: action
  source_slide: "Slide 2"
  text: "如果您无法判断电源情况，我们将安排工程师上门检查"
  needs_source_confirmation: true
- node_id: n007
  type: ask
  source_slide: "Slide 2"
  text: "无法确认"
  needs_source_confirmation: true
- node_id: n008
  type: branch
  source_slide: "Slide 2"
  text: "、有点火声和火花"
  needs_source_confirmation: true
- node_id: n009
  type: branch
  source_slide: "Slide 2"
  text: "、有时有，有时没有"
  needs_source_confirmation: true
- node_id: n010
  type: action
  source_slide: "Slide 2"
  text: "我为您安排人员上门检查"
  needs_source_confirmation: true
- node_id: n011
  type: ask
  source_slide: "Slide 2"
  text: "您可以用家中其他电器测试一下机器插座是否有电"
  needs_source_confirmation: true
- node_id: n012
  type: branch
  source_slide: "Slide 2"
  text: "有电"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 燃气灶 问题"] --> B["路由命中：点不着火/点火困难"]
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
  target_skill: gas-hob-no-ignition
  device_type: 燃气灶
  issue_type: 点不着火/点火困难
  dc_code: null
  action_type: dispatch
  video_required: false
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

### Slide 2
- 保不住火
- 声音问题
- 点火时间长
- 火焰异常
- 显示异常
- 按键不灵
- 锁定
- 点不着火
- 点火困难
- 点不着火
- 点火困难
- 适用于
- 200
- 系列燃气灶
- VG 23x xxx
- 请问是点不着火，还是火能点着手一松就熄灭？
- 是两边灶头打不着火，还是一边打不着火？
- 跳转至“保不住火”
- 按下旋钮时有
- ”
- 啪啪”声和点火花吗？
- 能听到“啪啪”的声音吗？
- 如果您无法判断电源情况，我们将安排工程师上门检查
- 点不着火

### Slide 3
- 保不住火
- 声音问题
- 点火时间长
- 火焰异常
- 显示异常
- 按键不灵
- 锁定
- 点不着火
- 点火困难
- 点不着火
- 点火困难
- 适用于
- 400
- 系列燃气灶
- VG 4xx
- 请问是点不着火，还是火能点着手一松就熄灭？
- 是两边灶头打不着火，还是一边打不着火？
- 跳转至“保不住火”
- 按下旋钮时有
- ”
- 啪啪”声和点火花吗？
- 能听到“啪啪”的声音吗？
- 如果您无法判断电源情况，我们将安排工程师上门检查
- 点不着火

### Slide 1
- 200/400
- 系列燃气灶、电热灶，电磁灶故障树
- 保不住火
- 声音问题
- 点火时间长
- 点不着火
- 点火困难
- 火焰异常
- 显示异常
- 按键不灵
- 锁定

### Slide 4
- 保不住火
- 声音问题
- 点火时间长
- 火焰异常
