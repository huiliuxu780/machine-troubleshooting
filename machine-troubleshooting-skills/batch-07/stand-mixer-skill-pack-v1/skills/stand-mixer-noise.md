---
name: stand-mixer-noise
description: Use when diagnosing or routing 厨师机 - 声音问题 from the enterprise troubleshooting source flow.
entry_keywords: ["厨师机", "声音问题", "声音", "噪音", "异响", "振动"]
---

# 厨师机 - 声音问题

## Source Scope

```yaml
source_batch: batch-07
source_file: zip-new-folder/新建文件夹/厨师机_V_1.0.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_厨师机_V_1.0.md
source_slides: ["Slide 6", "Slide 2"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `厨师机` with symptoms matching `声音问题` or these source keywords: 声音, 噪音, 异响, 振动.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["148100000000"]
action_markers:
  acc_or_phone_resolution: false
  dispatch_or_onsite: false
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
  source_slide: "Slide 6"
  text: "请问是电机工作时的嗡嗡声还是其它的声音？"
  needs_source_confirmation: true
- node_id: n002
  type: action
  source_slide: "Slide 6"
  text: "抱歉给您带来不便，我来为您安排服务"
  needs_source_confirmation: true
- node_id: n003
  type: action
  source_slide: "Slide 6"
  text: "寄修方案"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 厨师机 问题"] --> B["路由命中：声音问题"]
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
  target_skill: stand-mixer-noise
  device_type: 厨师机
  issue_type: 声音问题
  dc_code: null
  action_type: unknown
  video_required: false
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

### Slide 6
- 声音问题
- 金属摩擦声
- 电机嗡嗡声
- 请问是电机工作时的嗡嗡声还是其它的声音？
- 您不用担心，电机工作时会产生嗡嗡声，档速不同，声音大小也会不同
- 其他声音
- 在使用切丝附件时刀片有时会发出摩擦声，不用担心，您可以继续使用
- 抱歉给您带来不便，我来为您安排服务
- 寄修方案
- 整机
- 维修
- 方案
- 更换控制模块、安装组件、齿轮
- 寄修方案
- 整机
- 维修
- 方案
- 更换齿轮、安装组件
- 寄修方案
- 整机
- 维修
- 方案
- 更换控制模块、安装组件、齿轮
- 148100000000

### Slide 2
- Internal
- 厨师机故障树
- 适用型号
- MUM…
- CN
- 不工作
- 不通电
- 通电不工作
- 中途停机
- 声音问题
- 食物加工效果不好
- 附件无法安装
- 电源线收不回去
- 部分型号
