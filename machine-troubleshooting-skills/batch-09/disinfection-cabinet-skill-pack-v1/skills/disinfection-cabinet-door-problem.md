---
name: disinfection-cabinet-door-problem
description: Use when diagnosing or routing 消毒柜 - 门问题 from the enterprise troubleshooting source flow.
entry_keywords: ["消毒柜", "门问题", "门打不开", "门关不上", "门关不严", "门体", "门"]
---

# 消毒柜 - 门问题

## Source Scope

```yaml
source_batch: batch-09
source_file: zip-new-folder/新建文件夹/消毒柜故障树_V1.0.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_消毒柜故障树_V1.0.md
source_slides: ["Slide 2", "Slide 12", "Slide 3", "Slide 4"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `消毒柜` with symptoms matching `门问题` or these source keywords: 门打不开, 门关不上, 门关不严, 门体, 门.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["111100000000", "160100X10000", "160100X36000"]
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
  []
```

Reference files are linked for traceability. XLSX files and many PDFs have extracted Markdown under `source-ppts/extracted-references/`; PNG files may be metadata-only. Code meanings still require business validation before production use.

## Source-Derived Decision Nodes

```yaml
decision_nodes:
- node_id: n001
  type: ask
  source_slide: "Slide 12"
  text: "请问机器开始工作了吗？"
  needs_source_confirmation: true
- node_id: n002
  type: branch
  source_slide: "Slide 12"
  text: "用户接受解释"
  needs_source_confirmation: true
- node_id: n003
  type: branch
  source_slide: "Slide 12"
  text: "门打不开"
  needs_source_confirmation: true
- node_id: n004
  type: action
  source_slide: "Slide 12"
  text: "机器在工作的时候门是打不开的，建议您等程序结束后再开门"
  needs_source_confirmation: true
- node_id: n005
  type: branch
  source_slide: "Slide 12"
  text: "坚持要提前开门"
  needs_source_confirmation: true
- node_id: n006
  type: action
  source_slide: "Slide 12"
  text: "我为您安排工程师上门检查"
  needs_source_confirmation: true
- node_id: n007
  type: action
  source_slide: "Slide 12"
  text: "机器是正常的，建议"
  needs_source_confirmation: true
- node_id: n008
  type: action
  source_slide: "Slide 12"
  text: "您观察使用"
  needs_source_confirmation: true
- node_id: n009
  type: action
  source_slide: "Slide 12"
  text: "请您触摸"
  needs_source_confirmation: true
- node_id: n010
  type: branch
  source_slide: "Slide 12"
  text: "坚持要立即开门"
  needs_source_confirmation: true
- node_id: n011
  type: action
  source_slide: "Slide 12"
  text: "建议"
  needs_source_confirmation: true
- node_id: n012
  type: action
  source_slide: "Slide 12"
  text: "这是非常规的操作方法，除非在很紧急的情况下，否则不建议使用"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 消毒柜 问题"] --> B["路由命中：门问题"]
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
  target_skill: disinfection-cabinet-door-problem
  device_type: 消毒柜
  issue_type: 门问题
  dc_code: null
  action_type: dispatch
  video_required: false
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

### Slide 2
- 消
- 毒
- 柜
- 故
- 障
- 树
- 不工作
- 01
- 02
- 03
- 04
- 05
- 06
- 灯异常
- 按键异常
- 显示异常
- 不停机
- 门打不开
- 07
- 报警

### Slide 12
- 请问机器开始工作了吗？
- 用户接受解释
- 待机状态
- 06
- 门打不开
- 机器在工作的时候门是打不开的，建议您等程序结束后再开门
- 工作状态
- 坚持要提前开门
- 我为您安排工程师上门检查
- 机器是正常的，建议
- 您观察使用
- 请您触摸
- ”start/stop”
- 按键，机器会进入烘干模式（分解臭氧），工作
- 10
- 或
- 25
- 分钟，程序结束之后，门就可以打开了
- 坚持要立即开门
- 建议
- 您观察使用
- 这是非常规的操作方法，除非在很紧急的情况下，否则不建议使用
- 请持续触摸
- ”start/stop”

### Slide 3
- 请问厨房其他电器是否通电？
- 厨房其他插座有电
- 我为您
- 安排工程师上门
- 检查
- 请您联系物业或电工进行电路检查
- 厨房插座没有电
- 不工作
- -
- 不通电
- 01
- 111100000000
- No Power (display or illumination does not work
- 不通电
- 111100000000
- No Power (display or illumination does not work
- 不通电

### Slide 4
- 不工作
- -
