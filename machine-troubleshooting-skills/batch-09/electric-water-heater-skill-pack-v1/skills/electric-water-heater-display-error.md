---
name: electric-water-heater-display-error
description: Use when diagnosing or routing 电热水器 - 显示异常 from the enterprise troubleshooting source flow.
entry_keywords: ["电热水器", "显示异常", "显示异常", "故障代码", "E代码", "E 代码", "异常显示", "显示"]
---

# 电热水器 - 显示异常

## Source Scope

```yaml
source_batch: batch-09
source_file: zip-new-folder/新建文件夹/电热水器_V1.0.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_电热水器_V1.0.md
source_slides: ["Slide 2", "Slide 3", "Slide 4", "Slide 5"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `电热水器` with symptoms matching `显示异常` or these source keywords: 显示异常, 故障代码, E代码, E 代码, 异常显示, 显示.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["111100000000", "1500Q0000000", "A11000000000"]
action_markers:
  acc_or_phone_resolution: false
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
  type: ask
  source_slide: "Slide 3"
  text: "请问家里是否停电或者您可以用吹风等小电器试一下插座是否有电"
  needs_source_confirmation: true
- node_id: n002
  type: branch
  source_slide: "Slide 3"
  text: "插座有电"
  needs_source_confirmation: true
- node_id: n003
  type: branch
  source_slide: "Slide 3"
  text: "插座无电"
  needs_source_confirmation: true
- node_id: n004
  type: action
  source_slide: "Slide 3"
  text: "可能是电热水器所在插头出现故障，建议您找专业的电工检查处理"
  needs_source_confirmation: true
- node_id: n005
  type: branch
  source_slide: "Slide 3"
  text: "按复位键能通电"
  needs_source_confirmation: true
- node_id: n006
  type: action
  source_slide: "Slide 3"
  text: "这是电热水器的漏电保护功能，可能不小按到漏电实验按钮或瞬时电网干扰导致断电，您可以再观察使用"
  needs_source_confirmation: true
- node_id: n007
  type: branch
  source_slide: "Slide 3"
  text: "按复位键不通电"
  needs_source_confirmation: true
- node_id: n008
  type: action
  source_slide: "Slide 3"
  text: "我为您安排技术"
  needs_source_confirmation: true
- node_id: n009
  type: ask
  source_slide: "Slide 4"
  text: "您看一下工作待机灯是红色的吗？"
  needs_source_confirmation: true
- node_id: n010
  type: branch
  source_slide: "Slide 4"
  text: "工作待机灯红色"
  needs_source_confirmation: true
- node_id: n011
  type: branch
  source_slide: "Slide 4"
  text: "工作待机灯绿色"
  needs_source_confirmation: true
- node_id: n012
  type: action
  source_slide: "Slide 4"
  text: "目前机器处于待机状态，请您按下“工作"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 电热水器 问题"] --> B["路由命中：显示异常"]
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
  target_skill: electric-water-heater-display-error
  device_type: 电热水器
  issue_type: 显示异常
  dc_code: null
  action_type: dispatch
  video_required: false
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

### Slide 2
- 电热水器故障
- 不加热
- 不通电
- 通电不加热
- 加热慢
- 热水出水时间短
- 出水量小
- 水压低
- 漏水
- 异常显示
- 故障代码
- 漏电
- 跳闸
- 漏电
- 跳闸
- 声音问题
- 加热过度
- 出水有异味
- 按键问题
- 无反应
- 不灵敏
- 不出热水

### Slide 3
- 不通电
- 通电不加热
- 加热慢
- 请问家里是否停电或者您可以用吹风等小电器试一下插座是否有电
- 插座有电
- 未停过电
- 插座无电
- 可能是电热水器所在插头出现故障，建议您找专业的电工检查处理
- 您将插头重新插一下
- 如果插头有“复位”
- 按键的，您也可以按
- 一下
- 按复位键能通电
- 这是电热水器的漏电保护功能，可能不小按到漏电实验按钮或瞬时电网干扰导致断电，您可以再观察使用
- 按复位键不通电
- 我为您安排技术
- 人员上门检查
- 不加热
- 热水出水时间短
- 出水量小
- 水压低
- 漏水
- 异常显示
- 故障代码

### Slide 4
- 电热水器故障
- 不通电
- 通电不加热
- 加热慢
- 不加热
- 热水出水时间短
- 出水量小
- 水压低
- 漏水
- 异常显示
- 故障代码
- 漏电
- 跳闸
- 声音问题
- 加热过度
- 出水有异味
- 按键问题
- 不出热水
- 您看一下工作待机灯是红色的吗？
