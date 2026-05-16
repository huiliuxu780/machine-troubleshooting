---
name: built-in-beverage-machine-display-error
description: Use when diagnosing or routing 嵌饮机 - 显示异常 from the enterprise troubleshooting source flow.
entry_keywords: ["嵌饮机", "显示异常", "显示异常", "故障代码", "E代码", "E 代码", "异常显示", "显示"]
---

# 嵌饮机 - 显示异常

## Source Scope

```yaml
source_batch: batch-08
source_file: zip-new-folder/新建文件夹/嵌饮机故障树 V_1.00.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_嵌饮机故障树_V_1.00.md
source_slides: ["Slide 7", "Slide 9", "Slide 11", "Slide 2"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `嵌饮机` with symptoms matching `显示异常` or these source keywords: 显示异常, 故障代码, E代码, E 代码, 异常显示, 显示.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["138400000000", "13X600000000", "16B400XQ3000", "A18000000000"]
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
  source_slide: "Slide 7"
  text: "请问显示屏是否有异常图标"
  needs_source_confirmation: true
- node_id: n002
  type: branch
  source_slide: "Slide 7"
  text: "闪烁或"
  needs_source_confirmation: true
- node_id: n003
  type: ask
  source_slide: "Slide 7"
  text: "错误代码？"
  needs_source_confirmation: true
- node_id: n004
  type: branch
  source_slide: "Slide 7"
  text: "无异常显示"
  needs_source_confirmation: true
- node_id: n005
  type: ask
  source_slide: "Slide 7"
  text: "请您确认下水阀"
  needs_source_confirmation: true
- node_id: n006
  type: ask
  source_slide: "Slide 7"
  text: "是否打开"
  needs_source_confirmation: true
- node_id: n007
  type: ask
  source_slide: "Slide 7"
  text: "或者家中是否停水？"
  needs_source_confirmation: true
- node_id: n008
  type: branch
  source_slide: "Slide 7"
  text: "显示故障代码或图标"
  needs_source_confirmation: true
- node_id: n009
  type: ask
  source_slide: "Slide 7"
  text: "请问是哪个程序不出水？"
  needs_source_confirmation: true
- node_id: n010
  type: branch
  source_slide: "Slide 7"
  text: "水阀未开"
  needs_source_confirmation: true
- node_id: n011
  type: branch
  source_slide: "Slide 7"
  text: "水阀已开，未停水"
  needs_source_confirmation: true
- node_id: n012
  type: action
  source_slide: "Slide 7"
  text: "跳转至“"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 嵌饮机 问题"] --> B["路由命中：显示异常"]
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
  target_skill: built-in-beverage-machine-display-error
  device_type: 嵌饮机
  issue_type: 显示异常
  dc_code: null
  action_type: dispatch
  video_required: false
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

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
- 建议等正常通水后观察使用
- 热水
- 常温水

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

### Slide 11
- 异常显示或图标
- Internal
- 请问显示什么样的图标或代码？
- 其他显示
- 停水
- 请关闭电源后重启，如仍显示错误代码，我为您安排工程师上门
- 门打开的提示
- 集水盘
- 滤芯提醒
- 138400000000
- Alarm, error display is lit / sounds
- 报警，错误显示亮起
- 发出声音
- A18000000000
- 138400000000
- Alarm, error display is lit / sounds
- 报警，错误显示亮起
