---
name: disinfection-cabinet-not-working
description: Use when diagnosing or routing 消毒柜 - 不工作 from the enterprise troubleshooting source flow.
entry_keywords: ["消毒柜", "不工作", "不工作", "不启动", "通电不工作", "无法启动"]
---

# 消毒柜 - 不工作

## Source Scope

```yaml
source_batch: batch-09
source_file: zip-new-folder/新建文件夹/消毒柜故障树_V1.0.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_消毒柜故障树_V1.0.md
source_slides: ["Slide 4", "Slide 2", "Slide 3", "Slide 6"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `消毒柜` with symptoms matching `不工作` or these source keywords: 不工作, 不启动, 通电不工作, 无法启动.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["111100000000", "160100X36000", "17O7D5000000"]
action_markers:
  acc_or_phone_resolution: false
  dispatch_or_onsite: true
  transfer_or_specialist: false
  video_required_or_mentioned: false
  user_acceptance_branch: false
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
  type: branch
  source_slide: "Slide 4"
  text: "没有关到位"
  needs_source_confirmation: true
- node_id: n002
  type: action
  source_slide: "Slide 4"
  text: "建议您重新摆正餐具后关上"
  needs_source_confirmation: true
- node_id: n003
  type: branch
  source_slide: "Slide 4"
  text: "重新关门机器仍不能工作"
  needs_source_confirmation: true
- node_id: n004
  type: action
  source_slide: "Slide 4"
  text: "可能是门没有关好造成的，建议您继续观察使用"
  needs_source_confirmation: true
- node_id: n005
  type: action
  source_slide: "Slide 4"
  text: "转"
  needs_source_confirmation: true
- node_id: n006
  type: ask
  source_slide: "Slide 3"
  text: "请问厨房其他电器是否通电？"
  needs_source_confirmation: true
- node_id: n007
  type: branch
  source_slide: "Slide 3"
  text: "厨房其他插座有电"
  needs_source_confirmation: true
- node_id: n008
  type: branch
  source_slide: "Slide 3"
  text: "我为您"
  needs_source_confirmation: true
- node_id: n009
  type: action
  source_slide: "Slide 3"
  text: "安排工程师上门"
  needs_source_confirmation: true
- node_id: n010
  type: branch
  source_slide: "Slide 3"
  text: "检查"
  needs_source_confirmation: true
- node_id: n011
  type: action
  source_slide: "Slide 3"
  text: "请您联系物业或电工进行电路检查"
  needs_source_confirmation: true
- node_id: n012
  type: ask
  source_slide: "Slide 6"
  text: "请问是一直没有紫色光，还是工作一段时间后紫色灯熄灭了？"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 消毒柜 问题"] --> B["路由命中：不工作"]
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
  target_skill: disinfection-cabinet-not-working
  device_type: 消毒柜
  issue_type: 不工作
  dc_code: null
  action_type: dispatch
  video_required: false
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

### Slide 4
- 不工作
- -
- 通电不工作
- 01
- 160100X36000
- Mechanical damage
- door
- 门结构损坏
- 可能是餐具没有放到位，导致门
- 没有关到位
- 建议您重新摆正餐具后关上
- 门
- 重新关门机器仍不能工作
- 可能是门没有关好造成的，建议您继续观察使用
- 重新关门可以工作
- 跳
- 转
- “显示异常”
- 故障树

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

### Slide 6
- 请问是一直没有紫色光，还是工作一段时间后紫色灯熄灭了？
- 消毒程序一直不亮
- 紫外线灯管在消毒程序开始的时候才亮，进入到烘干程序后就关闭了，建议您再观察使用
- 程序工作一段时间后不亮
- 02
- 灯异常
- -
