---
name: steam-oven-light-not-working
description: Use when diagnosing or routing 蒸箱 - 照明灯不亮 from the enterprise troubleshooting source flow.
entry_keywords: ["蒸箱", "照明灯不亮", "照明灯", "灯不亮", "灯"]
---

# 蒸箱 - 照明灯不亮

## Source Scope

```yaml
source_batch: batch-04
source_file: zip-1/1/GGN_蒸箱故障树_V1.1.pptx
extracted_text: source-ppts/extracted-text/zip-1_1_GGN_蒸箱故障树_V1.1.md
source_slides: ["Slide 2", "Slide 14", "Slide 15"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `蒸箱` with symptoms matching `照明灯不亮` or these source keywords: 照明灯, 灯不亮, 灯.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["111100000000", "11A200000000", "160100X51000"]
action_markers:
  acc_or_phone_resolution: false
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
  source_slide: "Slide 14"
  text: "产品是否能工作"
  needs_source_confirmation: true
- node_id: n009
  type: branch
  source_slide: "Slide 14"
  text: "加热"
  needs_source_confirmation: true
- node_id: n010
  type: action
  source_slide: "Slide 14"
  text: "可能是灯故障，安排上门检查"
  needs_source_confirmation: true
- node_id: n011
  type: branch
  source_slide: "Slide 14"
  text: "可以工作"
  needs_source_confirmation: true
- node_id: n012
  type: action
  source_slide: "Slide 14"
  text: "建议断电"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 蒸箱 问题"] --> B["路由命中：照明灯不亮"]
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
  target_skill: steam-oven-light-not-working
  device_type: 蒸箱
  issue_type: 照明灯不亮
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

### Slide 14
- 微蒸烤（三合一）故障树
- Page 12
- Internal
- 灯不亮
- 160100X51000
- 产品是否能工作
- 加热
- 可能是灯故障，安排上门检查
- 可以工作
- 建议断电
- 1
- 分钟以上重新通电
- 不工作
- 建议您观察使用
- 恢复正常
- 我们安排上门检查
- 故障依旧

### Slide 15
- 版本记录
- 版本号
- 更新记录
- 变更人
- 生效日期
- V1.0
- 文件制作，适配
- CORN
- 系统，更新维护引导逻辑及诊断代码
- DC
- 张捷
- 2025
- 年
- 3
- 月
- V1.1
- 新增灯不亮故障树及诊断代码
- 张捷
- 2025
- 年
- 4
- 月
