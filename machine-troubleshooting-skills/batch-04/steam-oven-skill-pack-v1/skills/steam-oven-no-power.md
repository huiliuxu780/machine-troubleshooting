---
name: steam-oven-no-power
description: Use when diagnosing or routing 蒸箱 - 不通电 from the enterprise troubleshooting source flow.
entry_keywords: ["蒸箱", "不通电", "不通电", "没电", "无电", "不显示"]
---

# 蒸箱 - 不通电

## Source Scope

```yaml
source_batch: batch-04
source_file: zip-1/1/GGN_蒸箱故障树_V1.1.pptx
extracted_text: source-ppts/extracted-text/zip-1_1_GGN_蒸箱故障树_V1.1.md
source_slides: ["Slide 6", "Slide 2", "Slide 3", "Slide 4"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `蒸箱` with symptoms matching `不通电` or these source keywords: 不通电, 没电, 无电, 不显示.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["111100000000", "11A200000000", "130000000000", "17E000000000", "17E000000AA5", "17E000000Y06", "17E000000Y29"]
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
- path: "source-ppts/raw/zip-1/1/蒸烤箱故障代码.pdf"
  file_type: "pdf"
  parse_status: "parsed_basic_pdf_text"
  extracted_text: "source-ppts/extracted-references/zip-1_1_蒸烤箱故障代码.md"
```

Reference files are linked for traceability. XLSX files and many PDFs have extracted Markdown under `source-ppts/extracted-references/`; PNG files may be metadata-only. Code meanings still require business validation before production use.

## Source-Derived Decision Nodes

```yaml
decision_nodes:
- node_id: n001
  type: ask
  source_slide: "Slide 6"
  text: "水箱装满水还显示吗？"
  needs_source_confirmation: true
- node_id: n002
  type: branch
  source_slide: "Slide 6"
  text: "如果您使用的不是自来水"
  needs_source_confirmation: true
- node_id: n003
  type: action
  source_slide: "Slide 6"
  text: "矿物质水，机器可能会检测不到有水，建议您使用自来水"
  needs_source_confirmation: true
- node_id: n004
  type: branch
  source_slide: "Slide 6"
  text: "请别担心，只是水箱需要加水了"
  needs_source_confirmation: true
- node_id: n005
  type: action
  source_slide: "Slide 6"
  text: "建议客户观察使用"
  needs_source_confirmation: true
- node_id: n006
  type: branch
  source_slide: "Slide 6"
  text: "恢复"
  needs_source_confirmation: true
- node_id: n007
  type: action
  source_slide: "Slide 6"
  text: "派工"
  needs_source_confirmation: true
- node_id: n008
  type: branch
  source_slide: "Slide 2"
  text: "按键无反应"
  needs_source_confirmation: true
- node_id: n009
  type: action
  source_slide: "Slide 2"
  text: "机器是正常的，建议您再观察使用"
  needs_source_confirmation: true
- node_id: n010
  type: ask
  source_slide: "Slide 2"
  text: "请您检查家中其它电源插座是否有电？"
  needs_source_confirmation: true
- node_id: n011
  type: action
  source_slide: "Slide 2"
  text: "请联系电工或物业检查电路后，再试一下机器"
  needs_source_confirmation: true
- node_id: n012
  type: action
  source_slide: "Slide 2"
  text: "我们为您安排工程师上门服务"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 蒸箱 问题"] --> B["路由命中：不通电"]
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
  target_skill: steam-oven-no-power
  device_type: 蒸箱
  issue_type: 不通电
  dc_code: null
  action_type: dispatch
  video_required: true
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

### Slide 6
- 水箱装满水还显示吗？
- 如果您使用的不是自来水
- 矿物质水，机器可能会检测不到有水，建议您使用自来水
- 矿物质水试试
- 提示“请加满水箱”
- 或者显示水箱图标
- 不通电
- 通电不工作
- 显示代码
- 图标
- 底部有水
- 漏水
- 时钟
- 北京时间 无显示
- 食物不熟
- 蒸汽问题
- 按键无反应
- 耗水快、蒸制时进水不止
- 显示
- 不显示
- 水箱图标
- 提示加注水箱
- 请别担心，只是水箱需要加水了
- 建议客户观察使用

### Slide 2
- 蒸箱故障树
- Page 2
- 不通电
- 不通电
- 通电不工作
- 显示代码
- 图标
- 底部有水
- 漏水
- 时钟
- 北京时间 无显示
- 食物不熟
- 蒸汽问题
- 按键无反应
- 机器是正常的，建议您再观察使用
- 请您检查家中其它电源插座是否有电？
- 请联系电工或物业检查电路后，再试一下机器
- 打开蒸箱门后，照明灯亮不亮
- 请客户把旋钮调整到
- ”0”
- 以外的档位
- 无显示
- 插座没有电
- 插座有电

### Slide 3
- 蒸箱故障树
- Page 3
- Confidential
- 通电不工作
- 不通电
- 通电不工作
- 显示代码
- 图标
- 底部有水
- 漏水
- 时钟
- 北京时间 无显示
- 食物不熟
- 蒸汽问题
- 按键无反应
- 请问机器内部有加热的声音和蒸汽吗？
- 机器正在工作，当内部温度达到设定温度后，设置的工作时间才会倒计时。建议您再观察使用
