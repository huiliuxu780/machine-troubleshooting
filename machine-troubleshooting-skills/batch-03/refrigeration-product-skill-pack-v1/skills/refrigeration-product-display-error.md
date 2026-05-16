---
name: refrigeration-product-display-error
description: Use when diagnosing or routing 制冷产品 - 显示异常 from the enterprise troubleshooting source flow.
entry_keywords: ["制冷产品", "显示异常", "显示异常", "故障代码", "E代码", "E 代码", "异常显示", "显示"]
---

# 制冷产品 - 显示异常

## Source Scope

```yaml
source_batch: batch-03
source_file: zip-1/1/GGN_制冷产品故障树_V1.1.pptx
extracted_text: source-ppts/extracted-text/zip-1_1_GGN_制冷产品故障树_V1.1.md
source_slides: ["Slide 10", "Slide 2", "Slide 21", "Slide 22"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `制冷产品` with symptoms matching `显示异常` or these source keywords: 显示异常, 故障代码, E代码, E 代码, 异常显示, 显示.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["111100000000", "11A200000000", "130000000000", "13X600000000", "17E0000000LO", "B1A000000000", "B1X800000000", "B40500000000"]
action_markers:
  acc_or_phone_resolution: true
  dispatch_or_onsite: true
  transfer_or_specialist: false
  video_required_or_mentioned: true
  user_acceptance_branch: true
```

## Reference Files

```yaml
reference_files:
- path: "source-ppts/raw/zip-1/1/200系列嵌冰故障代码(在售).pdf"
  file_type: "pdf"
  parse_status: "parsed_basic_pdf_text"
  extracted_text: "source-ppts/extracted-references/zip-1_1_200系列嵌冰故障代码_在售_.md"
- path: "source-ppts/raw/zip-1/1/400系列嵌冰故障代码.pdf"
  file_type: "pdf"
  parse_status: "parsed_basic_pdf_text"
  extracted_text: "source-ppts/extracted-references/zip-1_1_400系列嵌冰故障代码.md"
```

Reference files are linked for traceability. XLSX files and many PDFs have extracted Markdown under `source-ppts/extracted-references/`; PNG files may be metadata-only. Code meanings still require business validation before production use.

## Source-Derived Decision Nodes

```yaml
decision_nodes:
- node_id: n001
  type: ask
  source_slide: "Slide 10"
  text: "请问冰箱的显示屏上显示什么？"
  needs_source_confirmation: true
- node_id: n002
  type: branch
  source_slide: "Slide 10"
  text: "14"
  needs_source_confirmation: true
- node_id: n003
  type: branch
  source_slide: "Slide 10"
  text: "提醒"
  needs_source_confirmation: true
- node_id: n004
  type: action
  source_slide: "Slide 10"
  text: "如果经常出现，建议用户联系物业"
  needs_source_confirmation: true
- node_id: n005
  type: action
  source_slide: "Slide 10"
  text: "跳转"
  needs_source_confirmation: true
- node_id: n006
  type: ask
  source_slide: "Slide 10"
  text: "请问照明灯是否会亮？"
  needs_source_confirmation: true
- node_id: n007
  type: branch
  source_slide: "Slide 10"
  text: "“温区”"
  needs_source_confirmation: true
- node_id: n008
  type: action
  source_slide: "Slide 10"
  text: "“记忆”任意按键，再观察"
  needs_source_confirmation: true
- node_id: n009
  type: ask
  source_slide: "Slide 10"
  text: "请问当地最近是否连续下雨？"
  needs_source_confirmation: true
- node_id: n010
  type: action
  source_slide: "Slide 10"
  text: "应该是潮湿引起的。建议您用干净的抹布擦干面板，再观察使用"
  needs_source_confirmation: true
- node_id: n011
  type: branch
  source_slide: "Slide 10"
  text: "ACC"
  needs_source_confirmation: true
- node_id: n012
  type: action
  source_slide: "Slide 10"
  text: "派工"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 制冷产品 问题"] --> B["路由命中：显示异常"]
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
  target_skill: refrigeration-product-display-error
  device_type: 制冷产品
  issue_type: 显示异常
  dc_code: null
  action_type: dispatch
  video_required: true
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

### Slide 10
- 显示
- LO
- 显示“℉”（华氏温度
- 不操作时
- 面板黑屏
- 始终黑屏
- 温度闪烁
- 无报警
- 请问冰箱的显示屏上显示什么？
- 显示
- 14
- 度
- 冷藏
- 温度指示灯不亮
- LO
- 表示电源电压过低，是一个提示功能，冰箱本身没有故障，等电压恢复后冰箱会正常显示
- 需要配件
- 提醒
- 如果经常出现，建议用户联系物业
- 跳转
- “
- 不通电（不制冷
- ”
- 请问照明灯是否会亮？

### Slide 2
- 冰箱
- 酒柜有单独的电源开关（打开门，在产品操作面板底部
- 操作面板上，您看下是否打开了
- 按下
- 有电源开关，但是电源未打开
- 您按下电源开关看一下能否通电
- 111100000000
- No Power (display or illumination does not work
- 不通电，显示屏和照明灯都不亮
- ACC
- 视频：无需
- 通电
- 无总电源开关
- 有电源开关，按了没反应
- 请问连接冰箱的电源插座有电吗？您可以用小电器（如吹风、给手机充电）检查一下
- 有电
- 我为您安排工程师上门检查
- 需要配件
- 无电
- 不方便检查
- 您可以联系物业检查家里的电路是否正常
- ACC
- 派工
- 客户接受

### Slide 21
- 请问您是刚刚开始使用冰箱吗？
- 不是，一直在使用
- 请确认水龙头是否有水
- 是的，开机
- 12
- 小时以内
- 请问您制冰功能打开了吗？
- 打开了
- 请您确认一下水龙头是否已开启，屏幕上已显示，温度设置在
- -18
- 以下
- 因为冰箱首次制冰时间较长，请您等待
- 12
- 小时以上
- 开启
- 没有开启
- 不出冰
