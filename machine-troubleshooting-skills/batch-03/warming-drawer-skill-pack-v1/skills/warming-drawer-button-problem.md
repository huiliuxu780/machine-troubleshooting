---
name: warming-drawer-button-problem
description: Use when diagnosing or routing 暖碟抽屉 - 按键问题 from the enterprise troubleshooting source flow.
entry_keywords: ["暖碟抽屉", "按键问题", "按键", "触摸", "面板"]
---

# 暖碟抽屉 - 按键问题

## Source Scope

```yaml
source_batch: batch-03
source_file: zip-1/1/GGN_暖碟(烹饪)抽屉故障树_V1.0.pptx
extracted_text: source-ppts/extracted-text/zip-1_1_GGN_暖碟_烹饪_抽屉故障树_V1.0.md
source_slides: ["Slide 2", "Slide 3", "Slide 5", "Slide 6"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `暖碟抽屉` with symptoms matching `按键问题` or these source keywords: 按键, 触摸, 面板.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["111100000000", "160100000000", "17E000000Y25", "A11000000000"]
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
- path: "source-ppts/raw/zip-1/1/AW240190CN故障代码.png"
  file_type: "png"
  parse_status: "metadata_only"
  extracted_text: "source-ppts/extracted-references/zip-1_1_AW240190CN故障代码.md"
```

Reference files are linked for traceability. XLSX files and many PDFs have extracted Markdown under `source-ppts/extracted-references/`; PNG files may be metadata-only. Code meanings still require business validation before production use.

## Source-Derived Decision Nodes

```yaml
decision_nodes:
- node_id: n001
  type: ask
  source_slide: "Slide 2"
  text: "的任意档位，上面的电源指示灯亮吗？"
  needs_source_confirmation: true
- node_id: n002
  type: branch
  source_slide: "Slide 2"
  text: "电源"
  needs_source_confirmation: true
- node_id: n003
  type: ask
  source_slide: "Slide 2"
  text: "您用家中其它小电器测试插座是否通电？"
  needs_source_confirmation: true
- node_id: n004
  type: action
  source_slide: "Slide 2"
  text: "建议找专业的电工上门检查家中电路"
  needs_source_confirmation: true
- node_id: n005
  type: ask
  source_slide: "Slide 2"
  text: "请问您是触摸按键还是旋钮档位的产品"
  needs_source_confirmation: true
- node_id: n006
  type: branch
  source_slide: "Slide 2"
  text: "插座有电"
  needs_source_confirmation: true
- node_id: n007
  type: action
  source_slide: "Slide 2"
  text: "我为您安排工程师上门检查"
  needs_source_confirmation: true
- node_id: n008
  type: ask
  source_slide: "Slide 2"
  text: "您检查一下电源插座有没有电？"
  needs_source_confirmation: true
- node_id: n009
  type: branch
  source_slide: "Slide 2"
  text: "电源灯不亮"
  needs_source_confirmation: true
- node_id: n010
  type: branch
  source_slide: "Slide 2"
  text: "电源灯亮"
  needs_source_confirmation: true
- node_id: n011
  type: action
  source_slide: "Slide 2"
  text: "档是关闭加热功能。现在电源指示灯亮，表示机器是正常的，建议您再使用观察"
  needs_source_confirmation: true
- node_id: n012
  type: ask
  source_slide: "Slide 2"
  text: "吗？"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 暖碟抽屉 问题"] --> B["路由命中：按键问题"]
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
  target_skill: warming-drawer-button-problem
  device_type: 暖碟抽屉
  issue_type: 按键问题
  dc_code: null
  action_type: dispatch
  video_required: false
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

### Slide 2
- 不通电
- 通电不加热
- 您将旋钮开关拧到
- 1~4
- 的任意档位，上面的电源指示灯亮吗？
- 电源
- 插座没电
- 操作方法
- 您用家中其它小电器测试插座是否通电？
- 建议找专业的电工上门检查家中电路
- 请问您是触摸按键还是旋钮档位的产品
- 电源
- 插座有电
- 我为您安排工程师上门检查
- 玻璃板损坏
- 不工作
- 密封条损坏变形
- 加热不足
- 慢
- 您检查一下电源插座有没有电？
- 电源灯不亮
- 电源指示灯闪烁
- 电源灯亮
- 0

### Slide 3
- 不通电
- 无电源线
- 通电不加热
- 0
- 档
- 机器是刚通电，还是一直使用的？
- 0
- 档代表关闭加热功能。建议您将旋钮调节至
- 1~4
- 档再观察
- 1~4
- 档
- 玻璃板损坏
- 不工作
- 密封条损坏变形
- 加热不足
- 慢
- 电源指示灯闪烁
- 请问您是触摸按键还是旋钮档位的产品
- 刚通电
- 15
- 分钟内
- 一直使用
- 我为您安排工程师上门检查

### Slide 5
- 玻璃板损坏
- 不工作
- 密封条损坏变形
- 加热不足
- 电源指示灯闪烁
- 请问抽屉是拉开还是
- 关闭的状态？
- 抽屉拉开
- 抽屉打开的状态下，指示灯闪烁是正常的。建议您再观察使用
- 我为您安排工程师上门检查
- 抽屉关闭
- 暖碟抽屉故障树
- 17E000000Y25
- Power setting flashes
- 电源灯闪烁
- 17E000000Y25
- Power setting flashes
