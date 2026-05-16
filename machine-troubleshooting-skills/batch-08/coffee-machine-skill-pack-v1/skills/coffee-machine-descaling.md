---
name: coffee-machine-descaling
description: Use when diagnosing or routing 咖啡机 - 除垢 from the enterprise troubleshooting source flow.
entry_keywords: ["咖啡机", "除垢", "除垢", "除钙", "Service Descale"]
---

# 咖啡机 - 除垢

## Source Scope

```yaml
source_batch: batch-08
source_file: zip-new-folder/新建文件夹/咖啡机 V_1.0.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_咖啡机_V_1.0.md
source_slides: ["Slide 5", "Slide 1", "Slide 2", "Slide 3"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `咖啡机` with symptoms matching `除垢` or these source keywords: 除垢, 除钙, Service Descale.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["17E000000Y29", "17E000000Y32", "17E000000Y33", "A12100000000", "A3XK00000000", "TCC78K751C", "TE501803CN", "TE515801CN", "TE603801CN", "TE607803CN", "TE711809CN", "TE803M09CN", "TES50189CN", "TES71181CN", "TK76K573CN"]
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
  source_slide: "Slide 5"
  text: "请问机器上有什么显示？"
  needs_source_confirmation: true
- node_id: n002
  type: branch
  source_slide: "Slide 5"
  text: "这是提醒您需要对机器进行钙化清洁"
  needs_source_confirmation: true
- node_id: n003
  type: action
  source_slide: "Slide 5"
  text: "跳转“异常显示"
  needs_source_confirmation: true
- node_id: n004
  type: branch
  source_slide: "Slide 5"
  text: "无显示"
  needs_source_confirmation: true
- node_id: n005
  type: action
  source_slide: "Slide 5"
  text: "跳转“不通电"
  needs_source_confirmation: true
- node_id: n006
  type: branch
  source_slide: "Slide 5"
  text: "无显示”"
  needs_source_confirmation: true
- node_id: n007
  type: action
  source_slide: "Slide 5"
  text: "可能是运行系统有杂质导致，建议多打几杯后再观察"
  needs_source_confirmation: true
- node_id: n008
  type: branch
  source_slide: "Slide 5"
  text: "如打出来的仍不是咖啡，需要"
  needs_source_confirmation: true
- node_id: n009
  type: action
  source_slide: "Slide 5"
  text: "安排工程师上门"
  needs_source_confirmation: true
- node_id: n010
  type: action
  source_slide: "Slide 5"
  text: "请您提供机器型号我为您指导"
  needs_source_confirmation: true
- node_id: n011
  type: ask
  source_slide: "Slide 3"
  text: "您看一下"
  needs_source_confirmation: true
- node_id: n012
  type: branch
  source_slide: "Slide 3"
  text: "咖啡豆箱中"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 咖啡机 问题"] --> B["路由命中：除垢"]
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
  target_skill: coffee-machine-descaling
  device_type: 咖啡机
  issue_type: 除垢
  dc_code: null
  action_type: unknown
  video_required: false
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

### Slide 5
- 咖啡机故障树
- 请问机器上有什么显示？
- 这是提醒您需要对机器进行钙化清洁
- 您可以参考说明书进行钙化清洁操作
- 这是提醒您需要对机器进行除垢操作
- 您可以参考说明书进行除钙操作
- 这是提醒您需要对机器进行清洁
- 您可以参考说明书进行清洁操作
- 显示
- Service
- Calc'n'Clean
- 17E000000Y33
- 显示
- Service Descale
- 17E000000Y29
- 显示
- Service
- Clean
- 17E000000Y32
- 跳转“异常显示
- 灯显”
- 其它显示
- 无显示
- 跳转“不通电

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
