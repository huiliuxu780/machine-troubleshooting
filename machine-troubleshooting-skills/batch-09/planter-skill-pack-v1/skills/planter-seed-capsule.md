---
name: planter-seed-capsule
description: Use when diagnosing or routing 种植机 - 种子胶囊问题 from the enterprise troubleshooting source flow.
entry_keywords: ["种植机", "种子胶囊问题", "种子胶囊问题", "胶囊贴纸", "收到的种子不符", "发错类型"]
---

# 种植机 - 种子胶囊问题

## Source Scope

```yaml
source_batch: batch-09
source_file: zip-new-folder/新建文件夹/种植机V_1.0.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_种植机V_1.0.md
source_slides: ["Slide 3", "Slide 2"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `种植机` with symptoms matching `种子胶囊问题` or these source keywords: 种子胶囊问题, 胶囊贴纸, 收到的种子不符, 发错类型.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["160100000000", "17X000000000"]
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
  type: branch
  source_slide: "Slide 3"
  text: "发错类型"
  needs_source_confirmation: true
- node_id: n002
  type: action
  source_slide: "Slide 3"
  text: "抱歉给您带来不便。建议您直接联系店铺客服（微信商城）进行退换或补发"
  needs_source_confirmation: true
- node_id: n003
  type: branch
  source_slide: "Slide 3"
  text: "这可能"
  needs_source_confirmation: true
- node_id: n004
  type: action
  source_slide: "Slide 3"
  text: "是由于运输期间的摇晃造成的胶囊表层破损。但不会影响商品本身的使用，请您放心"
  needs_source_confirmation: true
- node_id: n005
  type: ask
  source_slide: "Slide 3"
  text: "请问当前遇到了什么问题"
  needs_source_confirmation: true
- node_id: n006
  type: ask
  source_slide: "Slide 3"
  text: "？"
  needs_source_confirmation: true
- node_id: n007
  type: branch
  source_slide: "Slide 3"
  text: "种植前"
  needs_source_confirmation: true
- node_id: n008
  type: action
  source_slide: "Slide 3"
  text: "不派工，不准备配件"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 种植机 问题"] --> B["路由命中：种子胶囊问题"]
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
  target_skill: planter-seed-capsule
  device_type: 种植机
  issue_type: 种子胶囊问题
  dc_code: null
  action_type: dispatch
  video_required: false
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

### Slide 3
- 胶囊贴纸摩擦破损
- 挤压
- 棉岩边缘凸起
- 收到的种子
- 不符
- 发错类型
- 抱歉给您带来不便。建议您直接联系店铺客服（微信商城）进行退换或补发
- 这可能
- 是由于运输期间的摇晃造成的胶囊表层破损。但不会影响商品本身的使用，请您放心
- 请问当前遇到了什么问题
- ？
- 种植前
- -
- 种子胶囊问题
- 160100000000
- 17X000000000
- 不派工，不准备配件

### Slide 2
- Internal
- 种植机故障树
- 02
- S
- ample
- T
- e
- x
- t
- 0
- 2
- 03
- S
- ample
- T
- e
- x
- t
- 03
- 植物异常或死亡
- 种子不发芽
- 适用型号
- MSG…
- CN
