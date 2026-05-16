---
name: disinfection-cabinet-light-not-working
description: Use when diagnosing or routing 消毒柜 - 照明灯不亮 from the enterprise troubleshooting source flow.
entry_keywords: ["消毒柜", "照明灯不亮", "照明灯", "灯不亮", "灯"]
---

# 消毒柜 - 照明灯不亮

## Source Scope

```yaml
source_batch: batch-09
source_file: zip-new-folder/新建文件夹/消毒柜故障树_V1.0.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_消毒柜故障树_V1.0.md
source_slides: ["Slide 5", "Slide 10", "Slide 8", "Slide 2"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `消毒柜` with symptoms matching `照明灯不亮` or these source keywords: 照明灯, 灯不亮, 灯.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["13X600000000", "160100X01000", "160100X36000", "17O600000000", "17O700000000"]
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
  type: branch
  source_slide: "Slide 5"
  text: "显示屏亮"
  needs_source_confirmation: true
- node_id: n002
  type: action
  source_slide: "Slide 5"
  text: "机器是正常的，建议"
  needs_source_confirmation: true
- node_id: n003
  type: action
  source_slide: "Slide 5"
  text: "您观察使用"
  needs_source_confirmation: true
- node_id: n004
  type: ask
  source_slide: "Slide 5"
  text: "请任意按一个按键，看显示屏是否会亮？"
  needs_source_confirmation: true
- node_id: n005
  type: branch
  source_slide: "Slide 5"
  text: "开门后照明灯仍不亮"
  needs_source_confirmation: true
- node_id: n006
  type: action
  source_slide: "Slide 5"
  text: "我为您安排工程师上门检查"
  needs_source_confirmation: true
- node_id: n007
  type: action
  source_slide: "Slide 5"
  text: "转“"
  needs_source_confirmation: true
- node_id: n008
  type: ask
  source_slide: "Slide 10"
  text: "请问显示屏有什么显示？"
  needs_source_confirmation: true
- node_id: n009
  type: branch
  source_slide: "Slide 10"
  text: "照明灯亮"
  needs_source_confirmation: true
- node_id: n010
  type: ask
  source_slide: "Slide 10"
  text: "请问拉开机器的门，照明灯亮不亮？"
  needs_source_confirmation: true
- node_id: n011
  type: ask
  source_slide: "Slide 8"
  text: "请问机器是是否已经开始工作了吗？"
  needs_source_confirmation: true
- node_id: n012
  type: ask
  source_slide: "Slide 8"
  text: "或者询问请问现在门能打开吗"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 消毒柜 问题"] --> B["路由命中：照明灯不亮"]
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
  target_skill: disinfection-cabinet-light-not-working
  device_type: 消毒柜
  issue_type: 照明灯不亮
  dc_code: null
  action_type: dispatch
  video_required: false
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

### Slide 5
- 照明灯在机器拉开门的情况下才会亮起
- 显示屏亮
- 机器是正常的，建议
- 您观察使用
- 开门后照明灯
- 亮
- 02
- 灯异常
- -
- 照明灯不亮
- 请任意按一个按键，看显示屏是否会亮？
- 开门后照明灯仍不亮
- 我为您安排工程师上门检查
- 显示屏不亮
- 跳
- 转“
- 不通电
- ”故障树
- 17O700000000
- Inner
- light does not work
- 灯没有供电
- 17O700000000
- Inner

### Slide 10
- 显示
- 箭头
- 图标
- 04
- 显示
- 异常
- 请问显示屏有什么显示？
- 照明灯亮
- 没有任何显示
- 黑屏
- 这是时钟设定的提醒。您先按一下时钟按键，然后通过
- +/-
- 按键调到现在的时间
- 88:88/00:00
- 其他显示
- 请问拉开机器的门，照明灯亮不亮？
- 我为您安排工程师上门检查
- 提醒：断电后请重新设定始终，若不设定时钟，机器无法正常工作
- 显示屏显示“
- 00”
- 代表当前程序已经结束；此时您如果按任意按键，则会显示“
- 88”
- 这是正常的
- 00 / 88

### Slide 8
- 02
- 灯异常
- -
- 灯长亮
- 请问机器是是否已经开始工作了吗？
- 或者询问请问现在门能打开吗
- ?
- 重新关门后灯熄灭
- 程序
- 已启动
- 门不能打开
- 可能是餐具没有放到位，导致门没有关好，建议您重新摆正餐具后关上
- 门试一下呢？
- 未启动
- 门能打开
- 我为您安排工程师上门检查
- 重新关门灯仍长亮
