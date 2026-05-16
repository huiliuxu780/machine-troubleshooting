---
name: steam-oven-door-problem
description: Use when diagnosing or routing 蒸箱 - 门问题 from the enterprise troubleshooting source flow.
entry_keywords: ["蒸箱", "门问题", "门打不开", "门关不上", "门关不严", "门体", "门"]
---

# 蒸箱 - 门问题

## Source Scope

```yaml
source_batch: batch-08
source_file: zip-new-folder/新建文件夹/抽屉蒸箱_V1.0.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_抽屉蒸箱_V1.0.md
source_slides: ["Slide 7", "Slide 18", "Slide 22", "Slide 2"]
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
dc_codes: ["111100000000", "1500Q4000000", "160100XK2000", "690200000000", "A12200000000", "A50000000000", "A50100000000", "A50100163000"]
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
  type: ask
  source_slide: "Slide 7"
  text: "请问机器哪个部位有水？"
  needs_source_confirmation: true
- node_id: n002
  type: branch
  source_slide: "Slide 7"
  text: "底部的圆盘内（蒸发皿内"
  needs_source_confirmation: true
- node_id: n003
  type: branch
  source_slide: "Slide 7"
  text: "内腔底部少量积水"
  needs_source_confirmation: true
- node_id: n004
  type: action
  source_slide: "Slide 7"
  text: "烹饪结束后，内腔底部的圆盘内（蒸发皿）有水是正常的，建议每次使用后用海绵吸干，以免下次使用时有可能出现溢水的情况"
  needs_source_confirmation: true
- node_id: n005
  type: branch
  source_slide: "Slide 7"
  text: "水箱漏水"
  needs_source_confirmation: true
- node_id: n006
  type: action
  source_slide: "Slide 7"
  text: "您把出水口处的塞子按一下，如仍漏水安排工程师上门检查"
  needs_source_confirmation: true
- node_id: n007
  type: action
  source_slide: "Slide 7"
  text: "跳转至自购配件"
  needs_source_confirmation: true
- node_id: n008
  type: ask
  source_slide: "Slide 7"
  text: "您看一下水箱哪个位置漏水"
  needs_source_confirmation: true
- node_id: n009
  type: branch
  source_slide: "Slide 7"
  text: "出水口处"
  needs_source_confirmation: true
- node_id: n010
  type: branch
  source_slide: "Slide 7"
  text: "冷凝水"
  needs_source_confirmation: true
- node_id: n011
  type: ask
  source_slide: "Slide 7"
  text: "您可以检查一下蒸发皿处有没有水垢，如果有的话建议先使用除垢片清除水垢，然后在使用蒸制模式试一下"
  needs_source_confirmation: true
- node_id: n012
  type: branch
  source_slide: "Slide 7"
  text: "接受"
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

### Slide 7
- 请问机器哪个部位有水？
- 底部的圆盘内（蒸发皿内
- 内腔底部少量积水
- 烹饪结束后，内腔底部的圆盘内（蒸发皿）有水是正常的，建议每次使用后用海绵吸干，以免下次使用时有可能出现溢水的情况
- 水箱漏水
- 您把出水口处的塞子按一下，如仍漏水安排工程师上门检查
- 跳转至自购配件
- 您看一下水箱哪个位置漏水
- 出水口处
- 水箱损坏
- A12200000000
- A50100000000
- 漏水
- 冷凝水
- 您可以检查一下蒸发皿处有没有水垢，如果有的话建议先使用除垢片清除水垢，然后在使用蒸制模式试一下
- 接受
- 不接受
- 清理无效
- ACC
- A50100163000
- Leak / water drops at water dispenser
- 漏水
- A12200000000
- 积水

### Slide 18
- 微蒸烤（三合一）故障树
- Page 12
- Internal
- 门无法悬停
- 门站不住
- 您可以扶着门体感受门体停止位置
- 门体与机身位置呈
- 70
- 度
- -85
- 度的位置
- 扶到关停的位置再松手
- 门无法悬停
- 门站不住
- 派工
- 配件建议：铰链、密封材料（橡胶挡块
- 1106116
- 、润滑剂
- 311593
- ACC
- 接受
- 不接受
- 690200000000

### Slide 22
- 微蒸烤（三合一）故障树
- Page 12
- Internal
- 门体起雾
- 门密封不良，外部蒸汽进入形成冷凝水，不影响产品蒸制功能，可以继续使用
- 配件建议：门体（玻璃盖
- 23005105
- ACC
- 接受
- 派工
- 不接受
- 160100XK2000

### Slide 2
- 蒸箱故障树
- Page 2
- 不通电
- 机器是正常的，建议您再观察使用
