---
name: standard-refrigerator-display-error
description: Use when diagnosing or routing 普通冰箱 - 显示异常 from the enterprise troubleshooting source flow.
entry_keywords: ["普通冰箱", "显示异常", "显示异常", "故障代码", "E代码", "E 代码", "异常显示", "显示"]
---

# 普通冰箱 - 显示异常

## Source Scope

```yaml
source_batch: batch-05
source_file: zip-new-folder/新建文件夹/1.普通冰箱故障树_V1.0.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_1.普通冰箱故障树_V1.0.md
source_slides: ["Slide 13", "Slide 14", "Slide 15", "Slide 2"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `普通冰箱` with symptoms matching `显示异常` or these source keywords: 显示异常, 故障代码, E代码, E 代码, 异常显示, 显示.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["111100000000", "11A200000000", "130000000000", "13X600000000", "160100X01000", "17E000000000", "17E0000000LO", "17F000000000"]
action_markers:
  acc_or_phone_resolution: true
  dispatch_or_onsite: true
  transfer_or_specialist: false
  video_required_or_mentioned: true
  user_acceptance_branch: true
```

## Reference Files

```yaml
reference_files:
- path: "source-ppts/raw/zip-1/1/200系列嵌冰故障代码(在售).pdf"
  file_type: "pdf"
  parse_status: "parsed_basic_pdf_text"
  extracted_text: "source-ppts/extracted-references/zip-1_1_200系列嵌冰故障代码_在售_.md"
- path: "source-ppts/raw/zip-1/1/400系列嵌冰故障代码.pdf"
  file_type: "pdf"
  parse_status: "parsed_basic_pdf_text"
  extracted_text: "source-ppts/extracted-references/zip-1_1_400系列嵌冰故障代码.md"
```

Reference files are linked for traceability. XLSX files and many PDFs have extracted Markdown under `source-ppts/extracted-references/`; PNG files may be metadata-only. Code meanings still require business validation before production use.

## Source-Derived Decision Nodes

```yaml
decision_nodes:
- node_id: n001
  type: ask
  source_slide: "Slide 13"
  text: "请问冰箱的显示屏上显示什么？"
  needs_source_confirmation: true
- node_id: n002
  type: branch
  source_slide: "Slide 13"
  text: "14"
  needs_source_confirmation: true
- node_id: n003
  type: branch
  source_slide: "Slide 13"
  text: "提醒"
  needs_source_confirmation: true
- node_id: n004
  type: action
  source_slide: "Slide 13"
  text: "如果经常出现，建议用户联系物业"
  needs_source_confirmation: true
- node_id: n005
  type: action
  source_slide: "Slide 13"
  text: "跳转"
  needs_source_confirmation: true
- node_id: n006
  type: ask
  source_slide: "Slide 13"
  text: "请问照明灯是否会亮？"
  needs_source_confirmation: true
- node_id: n007
  type: action
  source_slide: "Slide 13"
  text: "屏幕在没有操作的情况下会进入休眠模式，不显示温度数值，是正常的一种状态，请您放心使用"
  needs_source_confirmation: true
- node_id: n008
  type: branch
  source_slide: "Slide 13"
  text: "“温区”"
  needs_source_confirmation: true
- node_id: n009
  type: action
  source_slide: "Slide 13"
  text: "“记忆”任意按键，再观察"
  needs_source_confirmation: true
- node_id: n010
  type: ask
  source_slide: "Slide 13"
  text: "请问当地最近是否连续下雨？"
  needs_source_confirmation: true
- node_id: n011
  type: action
  source_slide: "Slide 13"
  text: "应该是潮湿引起的。建议您用干净的抹布擦干面板，再观察使用"
  needs_source_confirmation: true
- node_id: n012
  type: branch
  source_slide: "Slide 13"
  text: "ACC"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 普通冰箱 问题"] --> B["路由命中：显示异常"]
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
  target_skill: standard-refrigerator-display-error
  device_type: 普通冰箱
  issue_type: 显示异常
  dc_code: null
  action_type: dispatch
  video_required: true
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

### Slide 13
- 显示
- LO
- 显示“℉”（华氏温度
- 不操作时
- 面板黑屏
- 始终黑屏
- 温度闪烁
- 无报警
- 请问冰箱的显示屏上显示什么？
- 显示
- 14
- 度
- 冷藏
- 温度指示灯不亮
- LO
- 表示电源电压过低，是一个提示功能，冰箱本身没有故障，等电压恢复后冰箱会正常显示
- 需要配件
- 提醒
- 如果经常出现，建议用户联系物业
- 跳转
- “
- 不通电（不制冷
- ”
- 请问照明灯是否会亮？

### Slide 14
- Page 13
- 显示
- E
- 开头的故障代码
- 请问冰箱上显示什么
- E
- 开头的代码
- 17E000000000
- Error
- code
- error
- display
- signal
- 对应的
- E
- 代码含义
- 派工
- ACC
- E
- 代码
- 视频：无需
- 对应的
- E
- 代码

### Slide 15
- Page 15
- 按键不灵
- 请问是否有按键的反馈音呢（嘀的一声）？
- 没有
- 有
- 我为您安排工程师上门检查
- 需要配件
- 您看下屏幕上的“锁定”
- “童锁”字符，或者一把锁的“🔒”图标是否亮起
- 未锁定
- 锁定了
- 请您提供冰箱型号，我指导您解除锁定即可
- 您可以用干净的抹布清洁显示屏表面再试试
- 清洁无效
- 无法解除
- 我为您安排工程师上门检查
- 需要配件
