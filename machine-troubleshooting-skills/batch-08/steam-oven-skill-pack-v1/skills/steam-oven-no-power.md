---
name: steam-oven-no-power
description: Use when diagnosing or routing 蒸箱 - 不通电 from the enterprise troubleshooting source flow.
entry_keywords: ["蒸箱", "不通电", "不通电", "没电", "无电", "不显示"]
---

# 蒸箱 - 不通电

## Source Scope

```yaml
source_batch: batch-08
source_file: zip-new-folder/新建文件夹/抽屉蒸箱_V1.0.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_抽屉蒸箱_V1.0.md
source_slides: ["Slide 2", "Slide 9"]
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
dc_codes: ["111100000000", "131500000320"]
action_markers:
  acc_or_phone_resolution: true
  dispatch_or_onsite: true
  transfer_or_specialist: false
  video_required_or_mentioned: true
  user_acceptance_branch: false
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
  type: branch
  source_slide: "Slide 2"
  text: "不通电"
  needs_source_confirmation: true
- node_id: n002
  type: action
  source_slide: "Slide 2"
  text: "机器是正常的，建议您再观察使用"
  needs_source_confirmation: true
- node_id: n003
  type: ask
  source_slide: "Slide 2"
  text: "如用户询问为什么不显示北京时间？请解释：可能是开启了时钟隐藏功能。（待机状态下，部分蒸汽炉的时钟是可以被隐藏的，您可以参考说明书基础设置章节进行设置"
  needs_source_confirmation: true
- node_id: n004
  type: ask
  source_slide: "Slide 2"
  text: "请您检查家中其它电源插座是否有电？"
  needs_source_confirmation: true
- node_id: n005
  type: action
  source_slide: "Slide 2"
  text: "请联系电工或物业检查电路后，再试一下机器"
  needs_source_confirmation: true
- node_id: n006
  type: action
  source_slide: "Slide 2"
  text: "我为您安排工程师上门检查"
  needs_source_confirmation: true
- node_id: n007
  type: ask
  source_slide: "Slide 2"
  text: "请您按下电源开关，选择程序后是否有 显示？"
  needs_source_confirmation: true
- node_id: n008
  type: branch
  source_slide: "Slide 2"
  text: "无显示"
  needs_source_confirmation: true
- node_id: n009
  type: branch
  source_slide: "Slide 9"
  text: "不显示"
  needs_source_confirmation: true
- node_id: n010
  type: action
  source_slide: "Slide 9"
  text: "请联系专业电工检查家里电路"
  needs_source_confirmation: true
- node_id: n011
  type: ask
  source_slide: "Slide 9"
  text: "请检查抽屉是否全部拉出"
  needs_source_confirmation: true
- node_id: n012
  type: action
  source_slide: "Slide 9"
  text: "请您将抽屉拉到位"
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

### Slide 2
- 蒸箱故障树
- Page 2
- 不通电
- 机器是正常的，建议您再观察使用
- 提醒
- 如用户询问为什么不显示北京时间？请解释：可能是开启了时钟隐藏功能。（待机状态下，部分蒸汽炉的时钟是可以被隐藏的，您可以参考说明书基础设置章节进行设置
- 请您检查家中其它电源插座是否有电？
- 请联系电工或物业检查电路后，再试一下机器
- 我为您安排工程师上门检查
- 请您按下电源开关，选择程序后是否有 显示？
- 无显示
- 插座没有电
- 插座有电
- 有显示
- 111100000000
- Internal
- 视频
- 无需
- 111100000000
- No Power (display or illumination does not work
- 不通电

### Slide 9
- 蒸箱故障树
- Page 6
- Internal
- 不显示
- 请您检查家中其它电源插座是否有电？
- 请联系专业电工检查家里电路
- 按下电源开关或选择程序后没有显示
- 插座没有电
- 插座有电
- 111100000000
- 视频
- 无需
- 131500000320
- Display dark
- 无显示
- 请检查抽屉是否全部拉出
- 否
- 是
- 请您将抽屉拉到位
- 机器恢复
- ACC
- 我为您安排工程师上门检查
- 故障依旧
- 断电重启
