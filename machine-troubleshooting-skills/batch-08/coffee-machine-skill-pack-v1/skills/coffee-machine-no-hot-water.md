---
name: coffee-machine-no-hot-water
description: Use when diagnosing or routing 咖啡机 - 不出热水 from the enterprise troubleshooting source flow.
entry_keywords: ["咖啡机", "不出热水", "不出热水", "No water dispensing"]
---

# 咖啡机 - 不出热水

## Source Scope

```yaml
source_batch: batch-08
source_file: zip-new-folder/新建文件夹/咖啡机 V_1.0.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_咖啡机_V_1.0.md
source_slides: ["Slide 3", "Slide 4", "Slide 6", "Slide 7"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `咖啡机` with symptoms matching `不出热水` or these source keywords: 不出热水, No water dispensing.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["111100000000", "133500000000", "17E000000AA5", "17E000000Y15", "A3XK00000000", "B1X800000000"]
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
  source_slide: "Slide 3"
  text: "您看一下"
  needs_source_confirmation: true
- node_id: n002
  type: branch
  source_slide: "Slide 3"
  text: "咖啡豆箱中"
  needs_source_confirmation: true
- node_id: n003
  type: ask
  source_slide: "Slide 3"
  text: "有没有咖啡豆"
  needs_source_confirmation: true
- node_id: n004
  type: ask
  source_slide: "Slide 3"
  text: "？"
  needs_source_confirmation: true
- node_id: n005
  type: branch
  source_slide: "Slide 3"
  text: "没有咖啡豆"
  needs_source_confirmation: true
- node_id: n006
  type: branch
  source_slide: "Slide 3"
  text: "我为您"
  needs_source_confirmation: true
- node_id: n007
  type: action
  source_slide: "Slide 3"
  text: "安排工程师上门"
  needs_source_confirmation: true
- node_id: n008
  type: branch
  source_slide: "Slide 3"
  text: "检查"
  needs_source_confirmation: true
- node_id: n009
  type: action
  source_slide: "Slide 3"
  text: "可能是咖啡豆含油量高，导致检测不到咖啡豆。建议您更换低油的咖啡豆或者手动搅拌一下咖啡豆，再重新尝试打咖啡"
  needs_source_confirmation: true
- node_id: n010
  type: action
  source_slide: "Slide 3"
  text: "这表示需要添加咖啡豆，请您添加咖啡豆后再观察使用"
  needs_source_confirmation: true
- node_id: n011
  type: ask
  source_slide: "Slide 4"
  text: "请问水箱中是否有足够的水？"
  needs_source_confirmation: true
- node_id: n012
  type: branch
  source_slide: "Slide 4"
  text: "操作"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 咖啡机 问题"] --> B["路由命中：不出热水"]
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
  target_skill: coffee-machine-no-hot-water
  device_type: 咖啡机
  issue_type: 不出热水
  dc_code: null
  action_type: unknown
  video_required: false
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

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
- 、更换咖啡豆，仍提示“添加咖啡豆”
- 2
- 、用户不愿意更换咖啡豆
- 钙化清洁
- 清洁
- 不通电
- 无显示
- 不出咖啡
- 检测不到水箱
- 水

### Slide 4
- 咖啡机故障树
- 请问水箱中是否有足够的水？
- 操作
- 指导用户水量应超过最低刻度线
- Min
- 且不要超过最大刻度线
- Max
- .
- 可能是水箱中检测水量的白色浮标卡住了，建议用细长的工具拨动一下，再尝试打咖啡
- 1
- 、拨动白色浮标无效
- 2
- 、用户不愿意拨动白色浮标
- 水箱水位过低会导致无法检测到水，请添加水后在尝试打咖啡
- 请问是检测不到水箱还是检测不到水？
- 检测不到
- 水箱
- 133500000000
- 检测不到
- 水
- 17E000000Y15
- 可能水箱没有放到位，建议您取出水箱重新摆放，再尝试打咖啡
- 如仍检测不到水箱，请再次来电，我为您
- 安排工程师上门

### Slide 6
- 咖啡机故障树
- 建议您断电重启，并将水箱取出重新摆放。如仍不出热水
- 您看下显示屏有没有英文代码提示或指示灯闪烁？
- 钙化清洁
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
- 有英文代码显示
- 跳转异常显示
