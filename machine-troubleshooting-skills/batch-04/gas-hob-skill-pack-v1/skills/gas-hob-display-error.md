---
name: gas-hob-display-error
description: Use when diagnosing or routing 燃气灶 - 显示异常 from the enterprise troubleshooting source flow.
entry_keywords: ["燃气灶", "显示异常", "显示异常", "故障代码"]
---

# 燃气灶 - 显示异常

## Source Scope

```yaml
source_batch: batch-04
source_file: zip-1/1/GGN_燃气灶故障树_V1.0.pptx
extracted_text: source-ppts/extracted-text/zip-1_1_GGN_燃气灶故障树_V1.0.md
source_slides: ["Slide 17", "Slide 20", "Slide 1", "Slide 2"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `燃气灶` with symptoms matching `显示异常` or these source keywords: 显示异常, 故障代码.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["111100000000", "11F000000000", "130000000000", "17E00000000E", "17E0000000E2", "19000000000", "C2X100000000", "C2X120000000"]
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
  source_slide: "Slide 17"
  text: "请问有没有选择功率"
  needs_source_confirmation: true
- node_id: n002
  type: ask
  source_slide: "Slide 17"
  text: "档位？"
  needs_source_confirmation: true
- node_id: n003
  type: ask
  source_slide: "Slide 17"
  text: "请您看一下锅具大小是否合适，并且锅底是通磁的？"
  needs_source_confirmation: true
- node_id: n004
  type: branch
  source_slide: "Slide 17"
  text: "提醒"
  needs_source_confirmation: true
- node_id: n005
  type: ask
  source_slide: "Slide 17"
  text: "锅具确认是合适的"
  needs_source_confirmation: true
- node_id: n006
  type: branch
  source_slide: "Slide 17"
  text: "选择功率"
  needs_source_confirmation: true
- node_id: n007
  type: action
  source_slide: "Slide 17"
  text: "档位之后机器才能工作，建议您再观察使用"
  needs_source_confirmation: true
- node_id: n008
  type: ask
  source_slide: "Slide 17"
  text: "请问机器上有什么显示吗？"
  needs_source_confirmation: true
- node_id: n009
  type: action
  source_slide: "Slide 17"
  text: "我为您安排人员上门检查"
  needs_source_confirmation: true
- node_id: n010
  type: branch
  source_slide: "Slide 17"
  text: "有无故障代码"
  needs_source_confirmation: true
- node_id: n011
  type: action
  source_slide: "Slide 17"
  text: "转到显示异常"
  needs_source_confirmation: true
- node_id: n012
  type: ask
  source_slide: "Slide 17"
  text: "是否开启演示模式"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 燃气灶 问题"] --> B["路由命中：显示异常"]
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
  target_skill: gas-hob-display-error
  device_type: 燃气灶
  issue_type: 显示异常
  dc_code: null
  action_type: dispatch
  video_required: true
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

### Slide 17
- 显示异常
- 声音问题
- 按键不灵
- 锁定
- 不通电
- 不显示
- 不工作
- 不工作
- -
- 通电不工作
- 200/400
- 系列通用
- 请问有没有选择功率
- 档位？
- 请您看一下锅具大小是否合适，并且锅底是通磁的？
- 提醒
- 使用磁铁吸合一下锅底，能吸住的就是通磁的锅具
- 磁性越强加热效果越好
- 锅具确认是合适的
- 选择功率
- 档位之后机器才能工作，建议您再观察使用
- 未选择
- 通电不工作
- 铁质油煎平底锅

### Slide 20
- 显示异常
- 声音问题
- 按键不灵
- 锁定
- 不工作
- 显示异常
- 整理故障代码类型
- 请问机器上显示了什么？
- 这是机器过热保护，请等机器冷却后，再使用
- 见故障代码清单
- 这是机器的余热警示，等表面冷却后，字母消失再使用
- 这代表电源电压过高，请联系电力部门处理
- 这是童锁功能，请您一直按住有钥匙图标或预约图标大约
- 4
- 秒或将旋钮放回，即可解除童锁
- 1
- 、
- FXXX
- EXXX
- H/h
- UXXX
- 其他
- 跳转到“显示
- E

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

### Slide 2
- 保不住火
- 声音问题
- 点火时间长
- 火焰异常
