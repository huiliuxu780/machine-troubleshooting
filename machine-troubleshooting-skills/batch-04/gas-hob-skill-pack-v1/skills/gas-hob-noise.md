---
name: gas-hob-noise
description: Use when diagnosing or routing 燃气灶 - 声音问题 from the enterprise troubleshooting source flow.
entry_keywords: ["燃气灶", "声音问题", "声音问题", "噪音", "异响"]
---

# 燃气灶 - 声音问题

## Source Scope

```yaml
source_batch: batch-04
source_file: zip-1/1/GGN_燃气灶故障树_V1.0.pptx
extracted_text: source-ppts/extracted-text/zip-1_1_GGN_燃气灶故障树_V1.0.md
source_slides: ["Slide 5", "Slide 18", "Slide 1", "Slide 2"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `燃气灶` with symptoms matching `声音问题` or these source keywords: 声音问题, 噪音, 异响.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["111100000000", "140000000000", "19000000000", "C2X100000000", "C2X120000000"]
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
- path: "source-ppts/raw/zip-1/1/电磁灶故障代码.xlsx"
  file_type: "xlsx"
  parse_status: "parsed_xlsx_xml"
  extracted_text: "source-ppts/extracted-references/zip-1_1_电磁灶故障代码.md"
```

Reference files are linked for traceability. XLSX files and many PDFs have extracted Markdown under `source-ppts/extracted-references/`; PNG files may be metadata-only. Code meanings still require business validation before production use.

## Source-Derived Decision Nodes

```yaml
decision_nodes:
- node_id: n001
  type: ask
  source_slide: "Slide 5"
  text: "请问是“砰砰”声、报警声还是其他的声音？"
  needs_source_confirmation: true
- node_id: n002
  type: ask
  source_slide: "Slide 5"
  text: "请问声音来自点火，关火，还是燃烧时？"
  needs_source_confirmation: true
- node_id: n003
  type: branch
  source_slide: "Slide 5"
  text: "、点火"
  needs_source_confirmation: true
- node_id: n004
  type: branch
  source_slide: "Slide 5"
  text: "其他声音"
  needs_source_confirmation: true
- node_id: n005
  type: action
  source_slide: "Slide 5"
  text: "我为您安排人员上门检查"
  needs_source_confirmation: true
- node_id: n006
  type: ask
  source_slide: "Slide 5"
  text: "请您检查一下是不是锅具底部直接压在了炉头上？"
  needs_source_confirmation: true
- node_id: n007
  type: ask
  source_slide: "Slide 5"
  text: "请问每次都有声音还是偶尔能听到？"
  needs_source_confirmation: true
- node_id: n008
  type: branch
  source_slide: "Slide 5"
  text: "燃烧时"
  needs_source_confirmation: true
- node_id: n009
  type: action
  source_slide: "Slide 5"
  text: "这是出火孔堵住导致的，建议您在大锅架上放个小锅架（或炒锅架）再试试"
  needs_source_confirmation: true
- node_id: n010
  type: branch
  source_slide: "Slide 5"
  text: "砰砰声"
  needs_source_confirmation: true
- node_id: n011
  type: action
  source_slide: "Slide 5"
  text: "这可能和气源有关，请您继续使用观察一段时间，如持续出现请联系我们"
  needs_source_confirmation: true
- node_id: n012
  type: branch
  source_slide: "Slide 5"
  text: "噗噗声"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 燃气灶 问题"] --> B["路由命中：声音问题"]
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
  target_skill: gas-hob-noise
  device_type: 燃气灶
  issue_type: 声音问题
  dc_code: null
  action_type: dispatch
  video_required: false
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

### Slide 5
- 保不住火
- 声音问题
- 点火时间长
- 火焰异常
- 显示异常
- 按键不灵
- 锁定
- 点不着火
- 声音问题
- 200/400
- 通用
- 请问是“砰砰”声、报警声还是其他的声音？
- 请问声音来自点火，关火，还是燃烧时？
- 1
- 、点火
- 2
- 、关火
- 其他声音
- 我为您安排人员上门检查
- 请您检查一下是不是锅具底部直接压在了炉头上？
- 请问每次都有声音还是偶尔能听到？
- 燃烧时
- 我为您安排人员上门检查
- 这是出火孔堵住导致的，建议您在大锅架上放个小锅架（或炒锅架）再试试

### Slide 18
- 显示异常
- 声音问题
- 按键不灵
- 锁定
- 不工作
- 声音问题
- 200/400
- 系列通用
- 请问您听到的是类似“嗡嗡”和“嗞嗞”声，还是其它声音？
- 听到这种声音的时候，机器能正常工作吗？
- 1
- 、类似“嗡嗡”声
- 2
- 、类似“嗞嗞”声
- 跳转至“显示异常”
- 我为您安排人员上门检查
- 机器在加热阶段，会有电流的声音，以及锅底震动与灶具表面碰撞发出的声音，加热停止后有散热阶段，风机会工作，发出“嗡嗡”声，程序结束后，声音才会消失
- 锅具底部与灶面之间有水
- 擦干水之后再试机
- 报警声
- 其他声音
- 能正常工作
- 不正常工作
- 跳转至“不工作”

### Slide 1
- 200/400
- 系列燃气灶、电热灶，电磁灶故障树
- 保不住火
- 声音问题
- 点火时间长
- 点不着火
- 点火困难
- 火焰异常
- 显示异常
- 按键不灵
- 锁定

### Slide 2
- 保不住火
- 声音问题
- 点火时间长
- 火焰异常
