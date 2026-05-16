---
name: built-in-beverage-machine-no-power
description: Use when diagnosing or routing 嵌饮机 - 不通电 from the enterprise troubleshooting source flow.
entry_keywords: ["嵌饮机", "不通电", "不通电", "没电", "无电", "不显示"]
---

# 嵌饮机 - 不通电

## Source Scope

```yaml
source_batch: batch-08
source_file: zip-new-folder/新建文件夹/嵌饮机故障树 V_1.00.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_嵌饮机故障树_V_1.00.md
source_slides: ["Slide 3", "Slide 16", "Slide 2"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `嵌饮机` with symptoms matching `不通电` or these source keywords: 不通电, 没电, 无电, 不显示.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["111100000000"]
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
  type: action
  source_slide: "Slide 3"
  text: "请您检查家中"
  needs_source_confirmation: true
- node_id: n002
  type: ask
  source_slide: "Slide 3"
  text: "厨房其他电器是否有电？"
  needs_source_confirmation: true
- node_id: n003
  type: branch
  source_slide: "Slide 3"
  text: "不工作"
  needs_source_confirmation: true
- node_id: n004
  type: branch
  source_slide: "Slide 3"
  text: "主电源已打开，显示屏有显示"
  needs_source_confirmation: true
- node_id: n005
  type: action
  source_slide: "Slide 3"
  text: "机器是正常的，建议您再观察使用"
  needs_source_confirmation: true
- node_id: n006
  type: action
  source_slide: "Slide 3"
  text: "建议您找物业或者专业电工检查家里电路问题"
  needs_source_confirmation: true
- node_id: n007
  type: branch
  source_slide: "Slide 3"
  text: "插座没电"
  needs_source_confirmation: true
- node_id: n008
  type: action
  source_slide: "Slide 3"
  text: "派工"
  needs_source_confirmation: true
- node_id: n009
  type: ask
  source_slide: "Slide 3"
  text: "请您检查机器的主电源开关是否已经打开了？（如图"
  needs_source_confirmation: true
- node_id: n010
  type: branch
  source_slide: "Slide 3"
  text: "Internal"
  needs_source_confirmation: true
- node_id: n011
  type: branch
  source_slide: "Slide 16"
  text: "杯满即停"
  needs_source_confirmation: true
- node_id: n012
  type: action
  source_slide: "Slide 16"
  text: "跳转异常显示"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 嵌饮机 问题"] --> B["路由命中：不通电"]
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
  target_skill: built-in-beverage-machine-no-power
  device_type: 嵌饮机
  issue_type: 不通电
  dc_code: null
  action_type: dispatch
  video_required: false
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

### Slide 3
- 请您检查家中
- 厨房其他电器是否有电？
- 不工作
- _
- 不通电
- 主电源已打开，显示屏有显示
- 机器是正常的，建议您再观察使用
- 建议您找物业或者专业电工检查家里电路问题
- 插座有电
- 插座没电
- 派工
- 请您检查机器的主电源开关是否已经打开了？（如图
- Internal
- 主电源已打开，显示屏无显示
- 提醒：电源插座通常预留在相邻的橱柜中
- 111100000000

### Slide 16
- 请您检查家中
- 厨房其他电器是否有电？
- 杯满即停
- 有
- 跳转异常显示
- 建议您找物业或者专业电工检查家里电路问题
- 插座有电
- 插座没电
- 派工
- 请问机器有没有异常显示
- Internal
- 主电源已打开，显示屏无显示
- 提醒：电源插座通常预留在相邻的橱柜中
- 111100000000
- No Power (display or illumination does not work
- 不通电

### Slide 2
- 出水不稳定（水量或大或小
- 声音问题
- 热水温度不够
- 异常显示或图标（含
- E
- 代码
- 不工作
- _
- 不通电
- 灯异常
- TDS
- 异常
- 提醒滤芯到期
- 不制冷（含不出冰水
- 异味
- 不出水
- 显示屏
- 按键异常
- 异物
- 杯满即停
