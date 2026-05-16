---
name: coffee-machine-no-power
description: Use when diagnosing or routing 咖啡机 - 不通电/无显示 from the enterprise troubleshooting source flow.
entry_keywords: ["咖啡机", "不通电/无显示", "不通电", "无显示", "No Power"]
---

# 咖啡机 - 不通电/无显示

## Source Scope

```yaml
source_batch: batch-08
source_file: zip-new-folder/新建文件夹/咖啡机 V_1.0.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_咖啡机_V_1.0.md
source_slides: ["Slide 7", "Slide 1", "Slide 2", "Slide 3"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `咖啡机` with symptoms matching `不通电/无显示` or these source keywords: 不通电, 无显示, No Power.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["111100000000", "A3XK00000000"]
action_markers:
  acc_or_phone_resolution: false
  dispatch_or_onsite: false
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
  type: ask
  source_slide: "Slide 7"
  text: "您检查机器的主电源开关是否已经打开"
  needs_source_confirmation: true
- node_id: n002
  type: ask
  source_slide: "Slide 7"
  text: "？"
  needs_source_confirmation: true
- node_id: n003
  type: branch
  source_slide: "Slide 7"
  text: "主电源没有打开"
  needs_source_confirmation: true
- node_id: n004
  type: action
  source_slide: "Slide 7"
  text: "现在机器未通电所以无法工作。请您打开电源开关后再"
  needs_source_confirmation: true
- node_id: n005
  type: action
  source_slide: "Slide 7"
  text: "使用观察"
  needs_source_confirmation: true
- node_id: n006
  type: branch
  source_slide: "Slide 7"
  text: "如图"
  needs_source_confirmation: true
- node_id: n007
  type: ask
  source_slide: "Slide 7"
  text: "请您使用电吹风等小家电测试一下机器电源插座是否有电？"
  needs_source_confirmation: true
- node_id: n008
  type: branch
  source_slide: "Slide 7"
  text: "主电源已打开"
  needs_source_confirmation: true
- node_id: n009
  type: branch
  source_slide: "Slide 7"
  text: "我为您"
  needs_source_confirmation: true
- node_id: n010
  type: action
  source_slide: "Slide 7"
  text: "安排工程师上门"
  needs_source_confirmation: true
- node_id: n011
  type: branch
  source_slide: "Slide 7"
  text: "检查"
  needs_source_confirmation: true
- node_id: n012
  type: action
  source_slide: "Slide 7"
  text: "建议您找电工解决线路问题后再使用观察"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 咖啡机 问题"] --> B["路由命中：不通电/无显示"]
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
  target_skill: coffee-machine-no-power
  device_type: 咖啡机
  issue_type: 不通电/无显示
  dc_code: null
  action_type: unknown
  video_required: false
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

### Slide 7
- 咖啡机故障树
- 请
- 您检查机器的主电源开关是否已经打开
- ？
- 111100000000
- 主电源没有打开
- 现在机器未通电所以无法工作。请您打开电源开关后再
- 使用观察
- 如图
- 请您使用电吹风等小家电测试一下机器电源插座是否有电？
- 主电源已打开
- 我为您
- 安排工程师上门
- 检查
- 建议您找电工解决线路问题后再使用观察
- 插座有电
- 插座没有电
- 打开主电源后仍无显示
- TE5/TE7
- 系列
- 钙化清洁
- 清洁
- 不通电
- 无显示

### Slide 1
- 检测不到水箱
- 水
- 不出咖啡
- 检测不到咖啡豆
- 不通电
- 无显示
- 异常显示
- 灯显
- 钙化清洁
- 除垢
- 清洁
- 咖啡机

### Slide 2
- 咖啡机故障树
- 检测不到水箱
- 水
- 不出咖啡
- 检测不到咖啡豆
- 不通电
- 无显示
- 异常显示
- 灯显
- 钙化清洁
- 除垢
- 清洁
- 奶泡问题

### Slide 3
- 咖啡机故障树
- 请
- 您看一下
- 咖啡豆箱中
- 有没有咖啡豆
- ？
- 没有咖啡豆
- 有咖啡豆
- 我为您
- 安排工程师上门
- 检查
- 可能是咖啡豆含油量高，导致检测不到咖啡豆。建议您更换低油的咖啡豆或者手动搅拌一下咖啡豆，再重新尝试打咖啡
- 这表示需要添加咖啡豆，请您添加咖啡豆后再观察使用
- 1
