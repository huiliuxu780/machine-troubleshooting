---
name: range-hood-display-error
description: Use when diagnosing or routing 烟机 - 显示异常 from the enterprise troubleshooting source flow.
entry_keywords: ["烟机", "显示异常", "显示异常", "故障代码", "E代码", "E 代码", "异常显示", "显示"]
---

# 烟机 - 显示异常

## Source Scope

```yaml
source_batch: batch-04
source_file: zip-1/1/GGN_烟机产品故障树_V1.0.pptx
extracted_text: source-ppts/extracted-text/zip-1_1_GGN_烟机产品故障树_V1.0.md
source_slides: ["Slide 14", "Slide 2", "Slide 3", "Slide 4"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `烟机` with symptoms matching `显示异常` or these source keywords: 显示异常, 故障代码, E代码, E 代码, 异常显示, 显示.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["111100000000", "130000000000", "140000000000", "B30300000000"]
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
  source_slide: "Slide 14"
  text: "请问机器上显示了什么？"
  needs_source_confirmation: true
- node_id: n002
  type: branch
  source_slide: "Slide 14"
  text: "显示异常"
  needs_source_confirmation: true
- node_id: n003
  type: branch
  source_slide: "Slide 14"
  text: "显示自清洁图标"
  needs_source_confirmation: true
- node_id: n004
  type: action
  source_slide: "Slide 14"
  text: "这不是故障，机器正在运行子清洁程序，建议程序结束之后再使用机器"
  needs_source_confirmation: true
- node_id: n005
  type: ask
  source_slide: "Slide 14"
  text: "请问这个图标在闪烁还是一直显示？"
  needs_source_confirmation: true
- node_id: n006
  type: action
  source_slide: "Slide 14"
  text: "这不是故障，是自清洁提醒，请您按一下自清洁按键，机器上会出现运行时间，程序结束后，显示会消失"
  needs_source_confirmation: true
- node_id: n007
  type: action
  source_slide: "Slide 14"
  text: "我为您安排技术人员上门检查"
  needs_source_confirmation: true
- node_id: n008
  type: branch
  source_slide: "Slide 14"
  text: "有声音的信号问题"
  needs_source_confirmation: true
- node_id: n009
  type: action
  source_slide: "Slide 14"
  text: "跳转到“显示"
  needs_source_confirmation: true
- node_id: n010
  type: branch
  source_slide: "Slide 14"
  text: "自清洁"
  needs_source_confirmation: true
- node_id: n011
  type: action
  source_slide: "Slide 14"
  text: "自清洁通过电加热溶解，在高温下均匀融化内部油污。 油烟机风机累计运转"
  needs_source_confirmation: true
- node_id: n012
  type: branch
  source_slide: "Slide 2"
  text: "滤网有积油"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 烟机 问题"] --> B["路由命中：显示异常"]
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
  target_skill: range-hood-display-error
  device_type: 烟机
  issue_type: 显示异常
  dc_code: null
  action_type: dispatch
  video_required: true
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

### Slide 14
- 闪烁
- 一直显示
- 请问机器上显示了什么？
- 显示异常
- 显示职能模式图标
- 显示自清洁图标
- 这不是故障，机器正在运行子清洁程序，建议程序结束之后再使用机器
- 这不是故障，这表示打开了自动通风功能，您只要按开关按键就可以取消这个功能
- 请问这个图标在闪烁还是一直显示？
- 这不是故障，是自清洁提醒，请您按一下自清洁按键，机器上会出现运行时间，程序结束后，显示会消失
- 我为您安排技术人员上门检查
- 无法关闭，发出长鸣声
- WIKI
- 相关链接
- 1.
- 吸油烟机自清洁功能的相关口径
- 2.
- 吸油烟机自动通风（即假日功能）功能的相关口径
- 吸力不足
- 声音问题
- 不工作
- 油烟倒灌
- 漏油
- 显示异常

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
