---
name: blender-no-power
description: Use when diagnosing or routing 料理机/手持式搅拌棒 - 不通电 from the enterprise troubleshooting source flow.
entry_keywords: ["料理机/手持式搅拌棒", "不通电", "不通电", "没电", "无电", "不显示"]
---

# 料理机/手持式搅拌棒 - 不通电

## Source Scope

```yaml
source_batch: batch-09
source_file: zip-new-folder/新建文件夹/料理机 V _1.0.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_料理机_V__1.0.md
source_slides: ["Slide 3", "Slide 2", "Slide 4", "Slide 5"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `料理机/手持式搅拌棒` with symptoms matching `不通电` or these source keywords: 不通电, 没电, 无电, 不显示.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["111100000000"]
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
  type: branch
  source_slide: "Slide 3"
  text: "插座有电"
  needs_source_confirmation: true
- node_id: n002
  type: ask
  source_slide: "Slide 3"
  text: "请您使用电吹风等小家电测试一下机器电源插座是否有电？"
  needs_source_confirmation: true
- node_id: n003
  type: action
  source_slide: "Slide 3"
  text: "建议您请专业的电工或者物业检查家中的电源"
  needs_source_confirmation: true
- node_id: n004
  type: action
  source_slide: "Slide 3"
  text: "生成特殊服务咨询任务"
  needs_source_confirmation: true
- node_id: n005
  type: action
  source_slide: "Slide 4"
  text: "建议您请专业的电工或者物业检查家中电源"
  needs_source_confirmation: true
- node_id: n006
  type: action
  source_slide: "Slide 4"
  text: "跳转至“"
  needs_source_confirmation: true
- node_id: n007
  type: ask
  source_slide: "Slide 4"
  text: "请您使用电吹风等小家电测试一下机器电源插座是否有电"
  needs_source_confirmation: true
- node_id: n008
  type: ask
  source_slide: "Slide 4"
  text: "？"
  needs_source_confirmation: true
- node_id: n009
  type: branch
  source_slide: "Slide 4"
  text: "不通电"
  needs_source_confirmation: true
- node_id: n010
  type: branch
  source_slide: "Slide 5"
  text: "档位已选择，没有声音"
  needs_source_confirmation: true
- node_id: n011
  type: action
  source_slide: "Slide 5"
  text: "请您将档位调至"
  needs_source_confirmation: true
- node_id: n012
  type: ask
  source_slide: "Slide 5"
  text: "档，有没有电机工作的声音？"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 料理机/手持式搅拌棒 问题"] --> B["路由命中：不通电"]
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
  target_skill: blender-no-power
  device_type: 料理机/手持式搅拌棒
  issue_type: 不通电
  dc_code: null
  action_type: unknown
  video_required: false
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

### Slide 3
- 手持式料理机故障
- 声音问题
- 食物加工效果不好
- 不工作
- 不通电
- 通电不工作
- 插座没电
- 插座有电
- 请您使用电吹风等小家电测试一下机器电源插座是否有电？
- 建议您请专业的电工或者物业检查家中的电源
- 生成特殊服务咨询任务
- 备注：产品组、故障现象、型号、
- 小家电维修
- 111100000000
- No Power (display or illumination does not work
- 不
- 通电

### Slide 2
- Internal
- 手持式搅拌棒故障树
- 适用型号
- MSM…
- CN
- 不通电
- 通电
- 不
- 工作
- 声音问题
- 食物加工效果不好
- ***

### Slide 4
- 插座有电
- 插座没
- 电
- 建议您请专业的电工或者物业检查家中电源
- 跳转至“
- 通电不工作
- ”
- 请您使用电吹风等小家电测试一下机器电源插座是否有电
- ？
- 不通电
- 111100000000
- No Power (display or illumination does not work
- 不
- 通电

### Slide 5
- 附件安装正确，不工作
- 档位已选择，有声音
- 档位已选择，没有声音
- 请您将档位调至
- 1
- 档，有没有电机工作的声音？
- 手持式料理机故障
- 请您将附件重新拔插，附件插入后听到“咔哒”声，表示装配到位，再重新试一下机器
- 声音问题
- 食物加工效果不好
- 不工作
- 不通电
- 通电不工作
- 生成特殊服务咨询任务
- 备注：产品组、故障现象、型号、
- 小家电维修
- 生成特殊服务咨询任务
- 备注：产品组、故障现象、型号、小家电咨询
- 111100000000
- No Power (display or illumination does not work
