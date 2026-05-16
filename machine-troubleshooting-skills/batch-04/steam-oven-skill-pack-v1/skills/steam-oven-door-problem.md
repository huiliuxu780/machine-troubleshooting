---
name: steam-oven-door-problem
description: Use when diagnosing or routing 蒸箱 - 门问题 from the enterprise troubleshooting source flow.
entry_keywords: ["蒸箱", "门问题", "门打不开", "门关不上", "门关不严", "门体", "门"]
---

# 蒸箱 - 门问题

## Source Scope

```yaml
source_batch: batch-04
source_file: zip-1/1/GGN_蒸箱故障树_V1.1.pptx
extracted_text: source-ppts/extracted-text/zip-1_1_GGN_蒸箱故障树_V1.1.md
source_slides: ["Slide 2", "Slide 4", "Slide 7", "Slide 8"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `蒸箱` with symptoms matching `门问题` or these source keywords: 门打不开, 门关不上, 门关不严, 门体, 门.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["111100000000", "11A200000000", "130000000000", "131500000320", "13X600000000", "1500Q4000000", "17E000000000", "17E000000Y06", "17E000000Y29", "A12200000000", "A50100000000", "A50100163000"]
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
  text: "按键无反应"
  needs_source_confirmation: true
- node_id: n002
  type: action
  source_slide: "Slide 2"
  text: "机器是正常的，建议您再观察使用"
  needs_source_confirmation: true
- node_id: n003
  type: ask
  source_slide: "Slide 2"
  text: "请您检查家中其它电源插座是否有电？"
  needs_source_confirmation: true
- node_id: n004
  type: action
  source_slide: "Slide 2"
  text: "请联系电工或物业检查电路后，再试一下机器"
  needs_source_confirmation: true
- node_id: n005
  type: action
  source_slide: "Slide 2"
  text: "我们为您安排工程师上门服务"
  needs_source_confirmation: true
- node_id: n006
  type: branch
  source_slide: "Slide 2"
  text: "分钟之后在通电"
  needs_source_confirmation: true
- node_id: n007
  type: action
  source_slide: "Slide 2"
  text: "建议您再观察使用"
  needs_source_confirmation: true
- node_id: n008
  type: ask
  source_slide: "Slide 4"
  text: "请问显示屏或机器操作面板上显示什么内容？"
  needs_source_confirmation: true
- node_id: n009
  type: branch
  source_slide: "Slide 4"
  text: "见水箱加水篇"
  needs_source_confirmation: true
- node_id: n010
  type: action
  source_slide: "Slide 4"
  text: "如果是正常的水，需要安排上门检查"
  needs_source_confirmation: true
- node_id: n011
  type: branch
  source_slide: "Slide 4"
  text: "提醒"
  needs_source_confirmation: true
- node_id: n012
  type: action
  source_slide: "Slide 4"
  text: "如提醒除垢或除垢未完成，机器无法工作。建议完成除垢程序"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 蒸箱 问题"] --> B["路由命中：门问题"]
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
  target_skill: steam-oven-door-problem
  device_type: 蒸箱
  issue_type: 门问题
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

### Slide 4
- 蒸箱故障树
- Page 4
- Internal
- 显示代码
- 图标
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
- 请问显示屏或机器操作面板上显示什么内容？
- 见水箱加水篇
- 这表示开启了童锁功能，您可以长按童锁键解锁
- 这是提示需要进行除垢操作了，请尽快使用专用的清洁
- 除垢物料运行程序。您可以按照说明书中的方法运行除垢程序
- 如果是正常的水，需要安排上门检查
- 提醒
- 如提醒除垢或除垢未完成，机器无法工作。建议完成除垢程序

### Slide 7
- 请问机器哪个部位有水？
- 底部的圆盘内（蒸发皿内
- 烹饪结束后，内腔底部的圆盘内（蒸发皿）有水是正常的，建议每次使用后用海绵吸干，以免下次使用时有可能出现溢水的情况
- 内腔底部积水多（或开门后水溢出
- 水箱漏水
- 请问水箱加满后使用了多长时间？水箱水是否消耗很快（也可以询问运行多久就提示缺水
- 跳转
- 耗水快
- 派工
- 十分种以内
- 20
- 分钟及以上
- 安排工程师上门检查
- 跳转至自购配件
- 您看一下水箱哪个位置漏水
- 其他
- 不确定
