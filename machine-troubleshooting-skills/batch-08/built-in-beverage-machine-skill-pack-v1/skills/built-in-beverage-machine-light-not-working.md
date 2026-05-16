---
name: built-in-beverage-machine-light-not-working
description: Use when diagnosing or routing 嵌饮机 - 照明灯不亮 from the enterprise troubleshooting source flow.
entry_keywords: ["嵌饮机", "照明灯不亮", "照明灯", "灯不亮", "灯"]
---

# 嵌饮机 - 照明灯不亮

## Source Scope

```yaml
source_batch: batch-08
source_file: zip-new-folder/新建文件夹/嵌饮机故障树 V_1.00.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_嵌饮机故障树_V_1.00.md
source_slides: ["Slide 2", "Slide 9", "Slide 14", "Slide 15"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `嵌饮机` with symptoms matching `照明灯不亮` or these source keywords: 照明灯, 灯不亮, 灯.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["13X600000000", "17E000000E04", "17E000000E07", "17E000000E12", "17E000000E13", "17E000000E16", "17E000000E18", "17E000000E21", "E000000E01", "E000000E02", "E000000E03", "E000000E05", "E000000E06", "E000000E08", "E000000E09", "E000000E11", "E000000E14", "E000000E15", "E000000E17", "E000000E19"]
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
  source_slide: "Slide 9"
  text: "请问现在灯是什么颜色的？"
  needs_source_confirmation: true
- node_id: n002
  type: branch
  source_slide: "Slide 9"
  text: "白色"
  needs_source_confirmation: true
- node_id: n003
  type: ask
  source_slide: "Slide 9"
  text: "请问显示屏上有其他显示嘛？"
  needs_source_confirmation: true
- node_id: n004
  type: branch
  source_slide: "Slide 9"
  text: "红色"
  needs_source_confirmation: true
- node_id: n005
  type: action
  source_slide: "Slide 9"
  text: "跳转至“"
  needs_source_confirmation: true
- node_id: n006
  type: action
  source_slide: "Slide 9"
  text: "请打开前舱门，关闭电源开关后重启，如仍显示错误代码，为您安排工程师上门"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 嵌饮机 问题"] --> B["路由命中：照明灯不亮"]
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
  target_skill: built-in-beverage-machine-light-not-working
  device_type: 嵌饮机
  issue_type: 照明灯不亮
  dc_code: null
  action_type: unknown
  video_required: false
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

### Slide 2
- 出水不稳定（水量或大或小
- 声音问题
- 热水温度不够
- 异常显示或图标（含
- E
- 代码
- 不工作
- _
- 不通电
- 灯异常
- TDS
- 异常
- 提醒滤芯到期
- 不制冷（含不出冰水
- 异味
- 不出水
- 显示屏
- 按键异常
- 异物
- 杯满即停

### Slide 9
- 氛围灯异常
- Internal
- 请问现在灯是什么颜色的？
- 白色
- 黄色
- 请问显示屏上有其他显示嘛？
- 在出水的时候，氛围灯会变成黄色。这是正常的
- 提醒：如显示屏出现滤芯更换提醒，背景灯也会变成黄色
- 白色是机器本身的氛围灯
- 红色
- 跳转至“
- 显示
- E
- 开头的故障代码
- ”
- 有
- 请打开前舱门，关闭电源开关后重启，如仍显示错误代码，为您安排工程师上门
- 无异常显示
- 13X600000000
- Light / display problems
- 灯
- 显示问题
- 13X600000000
- Light / display problems

### Slide 14
- 显示
- E
- 开头的故障代码
- Internal
- Internal
- 序号
- 状态显示
- diagnose code
- 1
- 水量灯红色，茗茶灯闪烁
- 17
- E000000E01
- 2
- 水量灯红色，出水按键闪烁
- 17
- E000000E02
- 3
- 水量灯红色，常温，茗茶和出水按键闪烁
- 17
- E000000E03
- 4
