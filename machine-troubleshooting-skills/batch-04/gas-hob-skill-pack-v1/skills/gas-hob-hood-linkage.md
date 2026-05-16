---
name: gas-hob-hood-linkage
description: Use when diagnosing or routing 燃气灶 - 烟机联动 from the enterprise troubleshooting source flow.
entry_keywords: ["燃气灶", "烟机联动", "烟机联动", "联动功能", "连接配对"]
---

# 燃气灶 - 烟机联动

## Source Scope

```yaml
source_batch: batch-04
source_file: zip-1/1/GGN_燃气灶故障树_V1.0.pptx
extracted_text: source-ppts/extracted-text/zip-1_1_GGN_燃气灶故障树_V1.0.md
source_slides: ["Slide 11"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `燃气灶` with symptoms matching `烟机联动` or these source keywords: 烟机联动, 联动功能, 连接配对.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["11A2Z4000000"]
action_markers:
  acc_or_phone_resolution: false
  dispatch_or_onsite: false
  transfer_or_specialist: false
  video_required_or_mentioned: true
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
  source_slide: "Slide 11"
  text: "请问之前使用过联动功能吗？"
  needs_source_confirmation: true
- node_id: n002
  type: branch
  source_slide: "Slide 11"
  text: "用户要求在线指导"
  needs_source_confirmation: true
- node_id: n003
  type: branch
  source_slide: "Slide 11"
  text: "暂不涉及"
  needs_source_confirmation: true
- node_id: n004
  type: action
  source_slide: "Slide 11"
  text: "请您重新建立联动后再尝试。我可以在线为您提供指导，您也可以参考灶具说明书建立联动"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 燃气灶 问题"] --> B["路由命中：烟机联动"]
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
  target_skill: gas-hob-hood-linkage
  device_type: 燃气灶
  issue_type: 烟机联动
  dc_code: null
  action_type: unknown
  video_required: true
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

### Slide 11
- 请问之前使用过联动功能吗？
- 用户要求在线指导
- 无法联动
- 联动异常
- GGN
- 暂不涉及
- 请您重新建立联动后再尝试。我可以在线为您提供指导，您也可以参考灶具说明书建立联动
- 未使用过
- 使用过
- 烟机和灶具必须同时带有联动功能，才能实现联动。您可以关注西门子家电
- 博世家电微信公众号，输入“烟机联动”就可以查看连接配对的视频及图文了
- 视频：已有
- 11A2Z4000000
- Does not start via remote control, manually start possible
- 不联动
