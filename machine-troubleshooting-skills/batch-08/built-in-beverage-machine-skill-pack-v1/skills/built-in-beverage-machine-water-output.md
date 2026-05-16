---
name: built-in-beverage-machine-water-output
description: Use when diagnosing or routing 嵌饮机 - 水路/出水问题 from the enterprise troubleshooting source flow.
entry_keywords: ["嵌饮机", "水路/出水问题", "出水", "不出水", "水量", "水压", "进水", "排水"]
---

# 嵌饮机 - 水路/出水问题

## Source Scope

```yaml
source_batch: batch-08
source_file: zip-new-folder/新建文件夹/嵌饮机故障树 V_1.00.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_嵌饮机故障树_V_1.00.md
source_slides: ["Slide 2", "Slide 5", "Slide 7", "Slide 14"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `嵌饮机` with symptoms matching `水路/出水问题` or these source keywords: 出水, 不出水, 水量, 水压, 进水, 排水.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["17E000000E04", "17E000000E07", "17E000000E12", "17E000000E13", "17E000000E16", "17E000000E18", "17E000000E21", "A303U2000000", "E000000E01", "E000000E02", "E000000E03", "E000000E05", "E000000E06", "E000000E08", "E000000E09", "E000000E11", "E000000E14", "E000000E15", "E000000E17", "E000000E19"]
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
  source_slide: "Slide 5"
  text: "请问机器端还是净水龙头端出水不稳？"
  needs_source_confirmation: true
- node_id: n002
  type: branch
  source_slide: "Slide 5"
  text: "净水龙头端"
  needs_source_confirmation: true
- node_id: n003
  type: ask
  source_slide: "Slide 5"
  text: "请问是否和机器端同时在放水"
  needs_source_confirmation: true
- node_id: n004
  type: branch
  source_slide: "Slide 5"
  text: "机器端"
  needs_source_confirmation: true
- node_id: n005
  type: action
  source_slide: "Slide 5"
  text: "派工"
  needs_source_confirmation: true
- node_id: n006
  type: ask
  source_slide: "Slide 5"
  text: "请问是机器端还是净水龙头端出水不稳"
  needs_source_confirmation: true
- node_id: n007
  type: action
  source_slide: "Slide 5"
  text: "机器端→ 热水比冷水小，解释正常，其他情况派工"
  needs_source_confirmation: true
- node_id: n008
  type: ask
  source_slide: "Slide 5"
  text: "净水龙头端→ 请问是否和机器端同时在放水→同时放：建议您先关闭其中一端，以保证能正常出水"
  needs_source_confirmation: true
- node_id: n009
  type: action
  source_slide: "Slide 5"
  text: "单独一路：派工"
  needs_source_confirmation: true
- node_id: n010
  type: ask
  source_slide: "Slide 5"
  text: "请问是哪个程序水量小？"
  needs_source_confirmation: true
- node_id: n011
  type: branch
  source_slide: "Slide 5"
  text: "常温程序"
  needs_source_confirmation: true
- node_id: n012
  type: action
  source_slide: "Slide 5"
  text: "建议您先关闭其中一端，以保证能正常出水"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 嵌饮机 问题"] --> B["路由命中：水路/出水问题"]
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
  target_skill: built-in-beverage-machine-water-output
  device_type: 嵌饮机
  issue_type: 水路/出水问题
  dc_code: null
  action_type: dispatch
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

### Slide 5
- 出水不稳定（水量或大或小
- Internal
- 由于热水是即热式，机器的功率是恒定的，所以温度越高，水量相对越小。这是正常的，请放心使用
- 请问机器端还是净水龙头端出水不稳？
- 净水龙头端
- 带加热的程序
- 请问是否和机器端同时在放水
- 机器端
- 派工
- A303U2000000
- Water flow too low
- 水流量过低
- A303U2000000
- Water flow too low
- 水流量过低
- 请问是机器端还是净水龙头端出水不稳
- 机器端→ 热水比冷水小，解释正常，其他情况派工
- 净水龙头端→ 请问是否和机器端同时在放水→同时放：建议您先关闭其中一端，以保证能正常出水
- 单独一路：派工
- 两边都不稳
- 请问是哪个程序水量小？
- 常温程序
- 建议您先关闭其中一端，以保证能正常出水
- 同时放

### Slide 7
- 不出水
- Internal
- 请问显示屏是否有异常图标
- 闪烁或
- E
- 开头的
- 错误代码？
- 无异常显示
- 请您确认下水阀
- 是否打开
- 或者家中是否停水？
- 显示故障代码或图标
- 请问是哪个程序不出水？
- 水阀未开
- 家中停水
- 水阀已开，未停水
- 跳转至“
- 显示
- E
- 开头的故障代码
- ”
