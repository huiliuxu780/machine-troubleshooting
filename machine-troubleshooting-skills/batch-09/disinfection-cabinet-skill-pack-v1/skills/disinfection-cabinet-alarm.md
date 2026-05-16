---
name: disinfection-cabinet-alarm
description: Use when diagnosing or routing 消毒柜 - 报警 from the enterprise troubleshooting source flow.
entry_keywords: ["消毒柜", "报警", "报警", "蜂鸣", "提示音"]
---

# 消毒柜 - 报警

## Source Scope

```yaml
source_batch: batch-09
source_file: zip-new-folder/新建文件夹/消毒柜故障树_V1.0.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_消毒柜故障树_V1.0.md
source_slides: ["Slide 2", "Slide 13"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `消毒柜` with symptoms matching `报警` or these source keywords: 报警, 蜂鸣, 提示音.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["138400000000"]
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
  type: ask
  source_slide: "Slide 13"
  text: "请稍用力将门往里推，看有没有报警声音了？"
  needs_source_confirmation: true
- node_id: n002
  type: action
  source_slide: "Slide 13"
  text: "门打开时间长会有报警提醒，请您将门关好声音就消失了"
  needs_source_confirmation: true
- node_id: n003
  type: branch
  source_slide: "Slide 13"
  text: "报警声音"
  needs_source_confirmation: true
- node_id: n004
  type: action
  source_slide: "Slide 13"
  text: "我为您安排工程师上门检查"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 消毒柜 问题"] --> B["路由命中：报警"]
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
  target_skill: disinfection-cabinet-alarm
  device_type: 消毒柜
  issue_type: 报警
  dc_code: null
  action_type: dispatch
  video_required: false
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

### Slide 2
- 消
- 毒
- 柜
- 故
- 障
- 树
- 不工作
- 01
- 02
- 03
- 04
- 05
- 06
- 灯异常
- 按键异常
- 显示异常
- 不停机
- 门打不开
- 07
- 报警

### Slide 13
- 报警
- 07
- 请稍用力将门往里推，看有没有报警声音了？
- 门打开时间长会有报警提醒，请您将门关好声音就消失了
- 门关好，报警消失
- 门关好
- 仍有
- 报警声音
- 我为您安排工程师上门检查
- 138400000000
- Alarm, error display is lit
- sounds
- 报警，错误显示亮起
- 发出声音
- 138400000000
- Alarm, error display is lit
- sounds
- 报警，错误显示亮起
- 发出声音
