---
name: refrigeration-product-accessory
description: Use when diagnosing or routing 制冷产品 - 配件/附件 from the enterprise troubleshooting source flow.
entry_keywords: ["制冷产品", "配件/附件", "配件", "附件", "安装到位"]
---

# 制冷产品 - 配件/附件

## Source Scope

```yaml
source_batch: batch-03
source_file: zip-1/1/GGN_制冷产品故障树_V1.1.pptx
extracted_text: source-ppts/extracted-text/zip-1_1_GGN_制冷产品故障树_V1.1.md
source_slides: ["Slide 2", "Slide 5", "Slide 10", "Slide 13"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `制冷产品` with symptoms matching `配件/附件` or these source keywords: 配件, 附件, 安装到位.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["111100000000", "11A200000000", "126000000000", "130000000000", "131500000000", "1384V7000000", "13X600000000", "160100X44000", "160100X51000", "160100X84000", "160100X89000", "160100X95000", "17E0000000LO", "17O700000000", "17X100000000"]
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
  source_slide: "Slide 2"
  text: "操作面板上，您看下是否打开了"
  needs_source_confirmation: true
- node_id: n002
  type: branch
  source_slide: "Slide 2"
  text: "按下"
  needs_source_confirmation: true
- node_id: n003
  type: ask
  source_slide: "Slide 2"
  text: "您按下电源开关看一下能否通电"
  needs_source_confirmation: true
- node_id: n004
  type: ask
  source_slide: "Slide 2"
  text: "请问连接冰箱的电源插座有电吗？您可以用小电器（如吹风、给手机充电）检查一下"
  needs_source_confirmation: true
- node_id: n005
  type: branch
  source_slide: "Slide 2"
  text: "有电"
  needs_source_confirmation: true
- node_id: n006
  type: action
  source_slide: "Slide 2"
  text: "我为您安排工程师上门检查"
  needs_source_confirmation: true
- node_id: n007
  type: branch
  source_slide: "Slide 2"
  text: "不方便检查"
  needs_source_confirmation: true
- node_id: n008
  type: ask
  source_slide: "Slide 2"
  text: "您可以联系物业检查家里的电路是否正常"
  needs_source_confirmation: true
- node_id: n009
  type: action
  source_slide: "Slide 2"
  text: "派工"
  needs_source_confirmation: true
- node_id: n010
  type: ask
  source_slide: "Slide 5"
  text: "请问显示屏 上“报警”字符"
  needs_source_confirmation: true
- node_id: n011
  type: ask
  source_slide: "Slide 5"
  text: "报警提示图标是否亮起？"
  needs_source_confirmation: true
- node_id: n012
  type: action
  source_slide: "Slide 5"
  text: "可能是冰箱内部温度升高引起的（如“停过电”或一次放入过多待冷却的食物），建议您在观察"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 制冷产品 问题"] --> B["路由命中：配件/附件"]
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
  target_skill: refrigeration-product-accessory
  device_type: 制冷产品
  issue_type: 配件/附件
  dc_code: null
  action_type: dispatch
  video_required: true
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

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

### Slide 5
- 报警
- 请问显示屏 上“报警”字符
- 报警提示图标是否亮起？
- 我为您安排工程师上门检查
- 可能是冰箱内部温度升高引起的（如“停过电”或一次放入过多待冷却的食物），建议您在观察
- 2-3
- 小时
- 需要配件
- 请您拔掉电源
- 5
- 分钟后重新通电，再观察一下
- 需要配件
- 跳转“
- 不制冷
- ”
- 制冷正常，显示正常
- 不制冷
- 请问冰箱是否为刚通电使用呢？
- 这是正常的，请您放心使用
- 冰箱刚通电时，箱内温度高于冰箱的报警温度，报警灯闪烁同时蜂鸣器发出报警声。按下报警键即可解除报警声。当箱内温度低于报警温度时，报警灯将自动熄灭
- 这是门未关好的提示。请您检查一下抽屉、玻璃搁盘、食物是不是挡住关门了，重新调整把门关好即可
- 门是关好的
- 重新调整把门关好即可，接受观察
- 门被挡住了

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
