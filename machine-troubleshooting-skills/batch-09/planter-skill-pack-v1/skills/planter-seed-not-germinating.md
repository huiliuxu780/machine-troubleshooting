---
name: planter-seed-not-germinating
description: Use when diagnosing or routing 种植机 - 种子不发芽 from the enterprise troubleshooting source flow.
entry_keywords: ["种植机", "种子不发芽", "种子不发芽", "萌芽期", "18°-25°", "岩棉"]
---

# 种植机 - 种子不发芽

## Source Scope

```yaml
source_batch: batch-09
source_file: zip-new-folder/新建文件夹/种植机V_1.0.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_种植机V_1.0.md
source_slides: ["Slide 4", "Slide 2", "Slide 5"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `种植机` with symptoms matching `种子不发芽` or these source keywords: 种子不发芽, 萌芽期, 18°-25°, 岩棉.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["160100000000", "17X000000000", "184000000000"]
action_markers:
  acc_or_phone_resolution: false
  dispatch_or_onsite: true
  transfer_or_specialist: false
  video_required_or_mentioned: true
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
  type: branch
  source_slide: "Slide 4"
  text: "这个温度对于植物来说太冷"
  needs_source_confirmation: true
- node_id: n002
  type: action
  source_slide: "Slide 4"
  text: "太热了，建议您放在合适的室温中"
  needs_source_confirmation: true
- node_id: n003
  type: ask
  source_slide: "Slide 4"
  text: "请问胶囊上部的贴纸是否完全撕去？"
  needs_source_confirmation: true
- node_id: n004
  type: ask
  source_slide: "Slide 4"
  text: "请问种子"
  needs_source_confirmation: true
- node_id: n005
  type: branch
  source_slide: "Slide 4"
  text: "胶囊的"
  needs_source_confirmation: true
- node_id: n006
  type: ask
  source_slide: "Slide 4"
  text: "生长环境是否控制在"
  needs_source_confirmation: true
- node_id: n007
  type: branch
  source_slide: "Slide 4"
  text: "18°-25°"
  needs_source_confirmation: true
- node_id: n008
  type: ask
  source_slide: "Slide 4"
  text: "之间？"
  needs_source_confirmation: true
- node_id: n009
  type: branch
  source_slide: "Slide 4"
  text: "种植中"
  needs_source_confirmation: true
- node_id: n010
  type: branch
  source_slide: "Slide 4"
  text: "已撕"
  needs_source_confirmation: true
- node_id: n011
  type: ask
  source_slide: "Slide 4"
  text: "请您查看一下岩棉是否湿润？"
  needs_source_confirmation: true
- node_id: n012
  type: action
  source_slide: "Slide 4"
  text: "建议您先将上面的贴纸撕掉，重新放入机器后待观察使用"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 种植机 问题"] --> B["路由命中：种子不发芽"]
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
  target_skill: planter-seed-not-germinating
  device_type: 种植机
  issue_type: 种子不发芽
  dc_code: null
  action_type: dispatch
  video_required: true
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

### Slide 4
- 不是
- 这个温度对于植物来说太冷
- 太热了，建议您放在合适的室温中
- 种子胶囊萌芽期范围
- 品种
- 萌芽期
- 生长期
- 成熟期
- 罗勒
- 第
- 7-
- 第
- 14
- 天
- 第
- 15
- 天
- -35
- 天
- 第
- 36
- 天
- -
- 第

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

### Slide 5
- 是
- 否
- 植株倒状
- 叶子长到灯罩，被灼伤卷起
- 岩棉出现绿藻
- 水盘内植物根茎发黑
- 腐烂
- 脱落
- 植物生虫
- 植株
- 枯萎，叶片卷缩
- 收割后不再生长
- 可能是因为一个孔中长出了多个植物造成的挤压，请及时修剪周边被挤倒的植株。同时确保水盘内的水量充足
- 如果错过了收割期，植物老了就无法再生长了。同时，收割时推荐留下根茎的高度要超过
- 1/3
- 或留下
- 3-5
