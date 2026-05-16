---
name: steam-oven-door-problem
description: Use when diagnosing or routing 蒸箱 - 门问题 from the enterprise troubleshooting source flow.
entry_keywords: ["蒸箱", "门问题", "门打不开", "门关不上", "门关不严", "门体", "门"]
---

# 蒸箱 - 门问题

## Source Scope

```yaml
source_batch: batch-05
source_file: zip-new-folder/新建文件夹/09-蒸箱故障树_V1.0.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_09-蒸箱故障树_V1.0.md
source_slides: ["Slide 2", "Slide 5", "Slide 7", "Slide 8"]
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
dc_codes: ["111100000000", "11A200000000", "1500Q4000000", "17E000000AA5", "17E000000ZO2", "A12200000000", "A50100000000", "A50100163000", "CD143KBT0W", "CD143KBT1W", "CD273GBS0W", "CD289ABS0W", "CD373GBS0W", "CD543KBT1W", "CD573GBS0W", "CD578GBS0W", "CD589ABS0W", "CDA589BS6W", "CDG573BR0W", "CDG578BS0W", "CS0AN2AS1W", "CS0T5MAB2W", "CS289ABS0W", "CS289ABS6W", "CS2R5E5W2W", "CS389ABS0W", "CS589ABS0H", "CS589ABS6W", "CS6K5R7B2W", "CS8J4DNB1W", "CSA589BB6W", "CSA589BS0W", "CSA589BS6W", "CSK5R46R2W", "CSR5E68G2W"]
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
  type: action
  source_slide: "Slide 2"
  text: "请您按下"
  needs_source_confirmation: true
- node_id: n008
  type: ask
  source_slide: "Slide 2"
  text: "程序后是否"
  needs_source_confirmation: true
- node_id: n009
  type: branch
  source_slide: "Slide 2"
  text: "有 显示"
  needs_source_confirmation: true
- node_id: n010
  type: ask
  source_slide: "Slide 2"
  text: "？"
  needs_source_confirmation: true
- node_id: n011
  type: branch
  source_slide: "Slide 2"
  text: "无显示"
  needs_source_confirmation: true
- node_id: n012
  type: ask
  source_slide: "Slide 5"
  text: "顾客使用的是什么水？（自来水、软化水或矿泉水、纯净水？"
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
- 提醒
- 如用户询问为什么不显示北京时间？请解释：可能是开启了时钟隐藏功能。（待机状态下，部分蒸汽炉的时钟是可以被隐藏的，您可以参考说明书基础设置章节进行设置
- 请您检查家中其它电源插座是否有电？
- 请联系电工或物业检查电路后，再试一下机器
- 我为您安排工程师上门检查
- 请您按下
- 电源开关
- 选择
- 程序后是否

### Slide 5
- 机器显示“
- E5121
- ”（仅出现在进口机器
- 顾客使用的是什么水？（自来水、软化水或矿泉水、纯净水？
- 机器端水硬度设置是多少？（根据参照表
- 自来水
- 机器端水硬度设置是多少？
- 应设置为
- 0
- 软化水或矿泉水
- 请使用矿泉水或自来水
- 纯净水
- 机器通过检测电导率检测是否有水，纯净水电导率过低，机器检测不到内部有水
- 烹饪时会将水蒸腾为蒸汽后再释放到腔体中，所以水质不会影响蒸汽品质，只需要定期除垢即可
- 解释口径
- 顾客是否方便为烤箱断电重启（可以通过空气开关断电）。观察使用
- 2024.6.12
- 新增
- 可能
- 是顾客水硬度设置高于实际用水的硬度
- 机器通过检测电导率来判断蒸汽发生器中是否有水。如果设置过高会导致机器认为蒸汽发生器进水故障，从而报
- E5121
- 安排服务工程师上门检查
- 顾客的设置正确

### Slide 7
- 您看一下机器型号是多少？
- 如果您使用的不是自来水，机器可能会检测不到有水，建议您使用自来水试试
- 提醒：部分机器通过检测电导率来检测是否有水，过滤水的电导率可能会影响检测结果
- 国产型号（含二合一蒸烤箱和纯蒸箱
- CS289ABS0W
- 、
- CS389ABS0W
- 、
- CS589ABS0H
- 、
- CSA589BS0W
- 、
- CS0AN2AS1W
- 、
- CS289ABS6W
- 、
- CS589ABS6W
