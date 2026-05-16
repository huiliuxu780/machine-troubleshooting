---
name: stand-mixer-not-working
description: Use when diagnosing or routing 厨师机 - 不工作 from the enterprise troubleshooting source flow.
entry_keywords: ["厨师机", "不工作", "不工作", "不启动", "通电不工作", "无法启动"]
---

# 厨师机 - 不工作

## Source Scope

```yaml
source_batch: batch-07
source_file: zip-new-folder/新建文件夹/厨师机_V_1.0.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_厨师机_V_1.0.md
source_slides: ["Slide 2", "Slide 3", "Slide 4", "Slide 5"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `厨师机` with symptoms matching `不工作` or these source keywords: 不工作, 不启动, 通电不工作, 无法启动.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["111100000000", "17X000000000", "MUMX50GXCN"]
action_markers:
  acc_or_phone_resolution: false
  dispatch_or_onsite: false
  transfer_or_specialist: false
  video_required_or_mentioned: false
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
  type: action
  source_slide: "Slide 3"
  text: "建议您请专业的电工或者物业检查家中电源"
  needs_source_confirmation: true
- node_id: n002
  type: action
  source_slide: "Slide 3"
  text: "跳转至“"
  needs_source_confirmation: true
- node_id: n003
  type: ask
  source_slide: "Slide 3"
  text: "请您使用电吹风等小家电测试一下机器电源插座是否有电"
  needs_source_confirmation: true
- node_id: n004
  type: ask
  source_slide: "Slide 3"
  text: "？"
  needs_source_confirmation: true
- node_id: n005
  type: branch
  source_slide: "Slide 3"
  text: "不工作"
  needs_source_confirmation: true
- node_id: n006
  type: branch
  source_slide: "Slide 4"
  text: "高速接口"
  needs_source_confirmation: true
- node_id: n007
  type: action
  source_slide: "Slide 4"
  text: "旋转臂按钮弹起"
  needs_source_confirmation: true
- node_id: n008
  type: action
  source_slide: "Slide 4"
  text: "旋转臂按钮未弹起"
  needs_source_confirmation: true
- node_id: n009
  type: ask
  source_slide: "Slide 4"
  text: "您看一下旋转臂旁边的方形按钮是否已经弹起？"
  needs_source_confirmation: true
- node_id: n010
  type: ask
  source_slide: "Slide 4"
  text: "请问您使用的是高速接口、中、速接口还是低速接口？"
  needs_source_confirmation: true
- node_id: n011
  type: ask
  source_slide: "Slide 4"
  text: "请您检查接口处的部件是否安装到位？（如搅拌碗、打发桨、搅拌杯、切丝附件等"
  needs_source_confirmation: true
- node_id: n012
  type: branch
  source_slide: "Slide 4"
  text: "请将中"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 厨师机 问题"] --> B["路由命中：不工作"]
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
  target_skill: stand-mixer-not-working
  device_type: 厨师机
  issue_type: 不工作
  dc_code: null
  action_type: unknown
  video_required: false
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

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

### Slide 3
- 插座有电
- 插座没
- 电
- 建议您请专业的电工或者物业检查家中电源
- 跳转至“
- 通电不工作
- ”
- 请您使用电吹风等小家电测试一下机器电源插座是否有电
- ？
- 不工作
- _
- 不通电
- 111100000000
- No Power (display or illumination does not work
- 不通电
- 111100000000
- No Power (display or illumination does not work
- 不通电

### Slide 4
- 按钮弹起
- 后仍
- 不工作
- 不工作
- _
- 通电不工作
- 用户要求在线指导
- 附件未装好
- 附件已装好
- 防护盖已装好
- 防护盖未装好
- 中速
- 接口或低速
- 接口
- 高速接口
- 旋转臂按钮弹起
- 旋转臂按钮未弹起
- 您看一下旋转臂旁边的方形按钮是否已经弹起？
- 请问您使用的是高速接口、中、速接口还是低速接口？
- 使用高速接口时，需要将中速和低速接口的防护盖装好，否则机器不工作
- 请您检查接口处的部件是否安装到位？（如搅拌碗、打发桨、搅拌杯、切丝附件等
- 请将中
- 速和低速接口的防护盖装
- 好，机器才能正常工作

### Slide 5
- 不工作
- _
- 中途停机
- 接受断电重启
- 不接受断电重启
- 断电重启无效
- 机器有过载保护功能，会自动停止工作，建议您将电源插头拔下，等
