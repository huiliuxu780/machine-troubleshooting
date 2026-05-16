---
name: coffee-machine-display-light-error
description: Use when diagnosing or routing 咖啡机 - 异常显示/灯显 from the enterprise troubleshooting source flow.
entry_keywords: ["咖啡机", "异常显示/灯显", "异常显示", "灯显", "英文代码", "指示灯闪烁"]
---

# 咖啡机 - 异常显示/灯显

## Source Scope

```yaml
source_batch: batch-03
source_file: zip-1/1/GGN_家用小电器(咖啡机)故障树_V1.1.pptx
extracted_text: source-ppts/extracted-text/zip-1_1_GGN_家用小电器_咖啡机_故障树_V1.1.md
source_slides: ["Slide 5", "Slide 2", "Slide 3", "Slide 4"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `咖啡机` with symptoms matching `异常显示/灯显` or these source keywords: 异常显示, 灯显, 英文代码, 指示灯闪烁.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["133500000000", "17E000000AA5", "17E000000Y15", "17E000000Y29", "17E000000Y32", "A12100000000", "A3XK00000000", "B1X800000000"]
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
  source_slide: "Slide 5"
  text: "建议您断电重启，并将水箱取出重新摆放。如仍不出热水"
  needs_source_confirmation: true
- node_id: n002
  type: ask
  source_slide: "Slide 5"
  text: "您看下显示屏有没有英文代码提示或指示灯闪烁？"
  needs_source_confirmation: true
- node_id: n003
  type: branch
  source_slide: "Slide 5"
  text: "有英文代码显示"
  needs_source_confirmation: true
- node_id: n004
  type: action
  source_slide: "Slide 5"
  text: "跳转异常显示"
  needs_source_confirmation: true
- node_id: n005
  type: branch
  source_slide: "Slide 5"
  text: "水箱已重新摆放"
  needs_source_confirmation: true
- node_id: n006
  type: action
  source_slide: "Slide 5"
  text: "我为您安排工程师上门服务"
  needs_source_confirmation: true
- node_id: n007
  type: ask
  source_slide: "Slide 2"
  text: "请您看一下"
  needs_source_confirmation: true
- node_id: n008
  type: branch
  source_slide: "Slide 2"
  text: "咖啡豆箱中"
  needs_source_confirmation: true
- node_id: n009
  type: ask
  source_slide: "Slide 2"
  text: "有没有咖啡豆？"
  needs_source_confirmation: true
- node_id: n010
  type: branch
  source_slide: "Slide 2"
  text: "没有咖啡豆"
  needs_source_confirmation: true
- node_id: n011
  type: branch
  source_slide: "Slide 2"
  text: "有咖啡豆"
  needs_source_confirmation: true
- node_id: n012
  type: action
  source_slide: "Slide 2"
  text: "我为您安排工程师上门检查"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 咖啡机 问题"] --> B["路由命中：异常显示/灯显"]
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
  target_skill: coffee-machine-display-light-error
  device_type: 咖啡机
  issue_type: 异常显示/灯显
  dc_code: null
  action_type: dispatch
  video_required: false
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

### Slide 5
- 不出热水
- 建议您断电重启，并将水箱取出重新摆放。如仍不出热水
- 您看下显示屏有没有英文代码提示或指示灯闪烁？
- 有英文代码显示
- 跳转异常显示
- 灯显
- 没有英文代码显示
- 水箱已重新摆放
- 我为您安排工程师上门服务
- B1X800000000
- No water dispensing
- 不出水
- B1X800000000
- No water dispensing
- 不出水
- 清洁
- 不通电
- 无显示
- 不出咖啡
- 检测不到水箱
- 水
- 检测不到咖啡豆
- 异常显示
- 灯显

### Slide 2
- 请您看一下
- 咖啡豆箱中
- 有没有咖啡豆？
- 没有咖啡豆
- 咖啡豆较少
- 有咖啡豆
- 我为您安排工程师上门检查
- 可能是咖啡豆含油量高，导致检测不到咖啡豆。建议您更换低油的咖啡豆或者手动搅拌一下咖啡豆，再重新尝试打咖啡
- 这表示需要添加咖啡豆，请您添加咖啡豆后再观察使用
- 1
- 、更换咖啡豆，仍提示“添加咖啡豆”
- 2
- 、用户不愿意更换咖啡豆
- A3XK00000000
- Coffee fill quantity inadequate (alternating, too low
- 咖啡填充量不足（交替，过低
- A3XK00000000
- Coffee fill quantity inadequate (alternating, too low
- 咖啡填充量不足（交替，过低
- 清洁
- 不通电
- 无显示
- 不出咖啡
- 检测不到水箱

### Slide 3
- 检测不到水箱
- 水
- 清洁
- 不通电
- 无显示
- 不出咖啡
- 检测不到水箱
- 水
- 检测不到咖啡豆
- 异常显示
- 灯显
- 除垢
- 不出热水
- 请问水箱中是否有足够的水？
- 操作
- 指导用户水量应超过最低刻度线
- Min
