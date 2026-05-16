---
name: range-hood-not-working
description: Use when diagnosing or routing 烟机 - 不工作 from the enterprise troubleshooting source flow.
entry_keywords: ["烟机", "不工作", "不工作", "不启动", "通电不工作", "无法启动"]
---

# 烟机 - 不工作

## Source Scope

```yaml
source_batch: batch-04
source_file: zip-1/1/GGN_烟机产品故障树_V1.0.pptx
extracted_text: source-ppts/extracted-text/zip-1_1_GGN_烟机产品故障树_V1.0.md
source_slides: ["Slide 5", "Slide 2", "Slide 3", "Slide 4"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `烟机` with symptoms matching `不工作` or these source keywords: 不工作, 不启动, 通电不工作, 无法启动.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["111100000000", "11A200000000", "131500000000", "140000000000", "AW442120CN", "B180E5000000", "B30300000000"]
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
  []
```

Reference files are linked for traceability. XLSX files and many PDFs have extracted Markdown under `source-ppts/extracted-references/`; PNG files may be metadata-only. Code meanings still require business validation before production use.

## Source-Derived Decision Nodes

```yaml
decision_nodes:
- node_id: n001
  type: ask
  source_slide: "Slide 5"
  text: "请问有机器上有什么显示？"
  needs_source_confirmation: true
- node_id: n002
  type: branch
  source_slide: "Slide 5"
  text: "通电不工作"
  needs_source_confirmation: true
- node_id: n003
  type: ask
  source_slide: "Slide 5"
  text: "请问是风机是一直不工作还是有时工作有时不不工作呢？"
  needs_source_confirmation: true
- node_id: n004
  type: branch
  source_slide: "Slide 5"
  text: "显示正常，电机不工作，照明灯正常"
  needs_source_confirmation: true
- node_id: n005
  type: branch
  source_slide: "Slide 5"
  text: "照明灯正常，无显示，电机不工作"
  needs_source_confirmation: true
- node_id: n006
  type: action
  source_slide: "Slide 5"
  text: "请您将厨房的空气开关断开"
  needs_source_confirmation: true
- node_id: n007
  type: action
  source_slide: "Slide 5"
  text: "分钟再重新通电观察。如还有问题，我们安排工程师上门检查"
  needs_source_confirmation: true
- node_id: n008
  type: action
  source_slide: "Slide 5"
  text: "我为您安排工程师上门检查"
  needs_source_confirmation: true
- node_id: n009
  type: branch
  source_slide: "Slide 2"
  text: "滤网有积油"
  needs_source_confirmation: true
- node_id: n010
  type: ask
  source_slide: "Slide 2"
  text: "请您看一下滤油网上是否有积油？"
  needs_source_confirmation: true
- node_id: n011
  type: action
  source_slide: "Slide 2"
  text: "我为您安排技术人员上门检查"
  needs_source_confirmation: true
- node_id: n012
  type: action
  source_slide: "Slide 2"
  text: "滤网油污太多，会导致烟机吸力减弱，建议您将滤网（导烟板）拆下清洗后再使用观察"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 烟机 问题"] --> B["路由命中：不工作"]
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
  target_skill: range-hood-not-working
  device_type: 烟机
  issue_type: 不工作
  dc_code: null
  action_type: dispatch
  video_required: true
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

### Slide 5
- 请问有机器上有什么显示？
- 通电不工作
- AL400192
- 所有按键灯闪烁
- AW442120CN
- 所有按键灯闪烁
- 请问是风机是一直不工作还是有时工作有时不不工作呢？
- 显示正常，电机不工作，照明灯正常
- 11A200000000
- Power supply available but no start function
- 有电源供应但没开始功能
- 不通电
- 通电
- 吸力不足
- 声音问题
- 不工作
- 油烟倒灌
- 漏油
- 显示异常
- 照明灯异常
- 按键无反应
- 无法联动
- 自动开启
- 其他问题

### Slide 2
- 吸力不足
- 滤网无积油
- 滤网有积油
- 请您看一下滤油网上是否有积油？
- 我为您安排技术人员上门检查
- 滤网油污太多，会导致烟机吸力减弱，建议您将滤网（导烟板）拆下清洗后再使用观察
- B30300000000
- Suction problem
- 吸力问题
- 提醒：如果是多层复合滤网，建议使用洗碗机高温程序清洗，如果没有洗碗机需使用清洁剂配合高温热水浸泡后彻底清洗
- 吸力不足
- 声音问题
- 不工作
- 油烟倒灌
- 漏油
- 显示异常
- 照明灯异常
- 按键无反应
- 无法联动
- 自动开启
- 其他问题
- B30300000000
- Suction problem
- 吸力问题

### Slide 3
- 1.
- 用户不接受
- 2.
- 清理无效
- 1.
- 不规则运转声音
- 2.
- 金属碰撞的声音
- 3.
- 其他声音
- 新机
- 使用
- 12
- 个月以上
- 呼呼的风声
- 请问是类似“呼呼”的风声吗？
- 我为您安排技术人员上门检查
