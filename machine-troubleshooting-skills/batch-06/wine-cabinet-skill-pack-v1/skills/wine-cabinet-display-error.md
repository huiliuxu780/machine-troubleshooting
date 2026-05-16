---
name: wine-cabinet-display-error
description: Use when diagnosing or routing 酒柜 - 显示异常 from the enterprise troubleshooting source flow.
entry_keywords: ["酒柜", "显示异常", "显示异常", "故障代码", "E代码", "E 代码", "异常显示", "显示"]
---

# 酒柜 - 显示异常

## Source Scope

```yaml
source_batch: batch-06
source_file: zip-new-folder/新建文件夹/4.酒柜故障树_V1.0.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_4.酒柜故障树_V1.0.md
source_slides: ["Slide 9", "Slide 2", "Slide 7", "Slide 8"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `酒柜` with symptoms matching `显示异常` or these source keywords: 显示异常, 故障代码, E代码, E 代码, 异常显示, 显示.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["130000000000", "13X600000000", "17E0000000LO", "A12200000000", "A50100000000", "B2C200000000", "B42000000000"]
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
- path: "source-ppts/raw/zip-1/1/200系列酒柜故障代码.xlsx"
  file_type: "xlsx"
  parse_status: "parsed_xlsx_xml"
  extracted_text: "source-ppts/extracted-references/zip-1_1_200系列酒柜故障代码.md"
```

Reference files are linked for traceability. XLSX files and many PDFs have extracted Markdown under `source-ppts/extracted-references/`; PNG files may be metadata-only. Code meanings still require business validation before production use.

## Source-Derived Decision Nodes

```yaml
decision_nodes:
- node_id: n001
  type: ask
  source_slide: "Slide 9"
  text: "请问冰箱的显示屏上显示什么？"
  needs_source_confirmation: true
- node_id: n002
  type: branch
  source_slide: "Slide 9"
  text: "提醒"
  needs_source_confirmation: true
- node_id: n003
  type: action
  source_slide: "Slide 9"
  text: "如果经常出现，建议用户联系物业"
  needs_source_confirmation: true
- node_id: n004
  type: action
  source_slide: "Slide 9"
  text: "跳转"
  needs_source_confirmation: true
- node_id: n005
  type: ask
  source_slide: "Slide 9"
  text: "请问照明灯是否会亮？"
  needs_source_confirmation: true
- node_id: n006
  type: action
  source_slide: "Slide 9"
  text: "屏幕在没有操作的情况下会进入休眠模式，不显示温度数值，是正常的一种状态，请您放心使用"
  needs_source_confirmation: true
- node_id: n007
  type: branch
  source_slide: "Slide 9"
  text: "“温区”"
  needs_source_confirmation: true
- node_id: n008
  type: action
  source_slide: "Slide 9"
  text: "“记忆”任意按键，再观察"
  needs_source_confirmation: true
- node_id: n009
  type: ask
  source_slide: "Slide 9"
  text: "请问当地最近是否连续下雨？"
  needs_source_confirmation: true
- node_id: n010
  type: action
  source_slide: "Slide 9"
  text: "应该是潮湿引起的。建议您用干净的抹布擦干面板，再观察使用"
  needs_source_confirmation: true
- node_id: n011
  type: branch
  source_slide: "Slide 9"
  text: "ACC"
  needs_source_confirmation: true
- node_id: n012
  type: action
  source_slide: "Slide 9"
  text: "派工"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 酒柜 问题"] --> B["路由命中：显示异常"]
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
  target_skill: wine-cabinet-display-error
  device_type: 酒柜
  issue_type: 显示异常
  dc_code: null
  action_type: dispatch
  video_required: true
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

### Slide 9
- 显示
- LO
- 显示“℉”（华氏温度
- 不操作时
- 面板黑屏
- 始终黑屏
- 温度闪烁
- 无报警
- 请问冰箱的显示屏上显示什么？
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
- 屏幕在没有操作的情况下会进入休眠模式，不显示温度数值，是正常的一种状态，请您放心使用
- 可能是当前间室内的温度过高，您按一下“报警”
- “温区”
- “记忆”任意按键，再观察
- 2~3

### Slide 2
- 酒柜故障树
- Page 2
- Internal
- 不
- 停机
- 请问酒柜是刚通电使用还
- 是已经使用一段时间了？
- 刚通电使用
- 使用一段时间
- 一直用着
- 刚通电使用，内部的温度会较高，需要较长的时间才能将温度降下来
- 建议你再观察
- 3-4
- 个小时
- 酒柜的门是关好的吗？
- 门是关好的
- 门没有关好
- 门未关好，酒柜就无法
- 达到设定
- 温度，所以会一直工作
- 建议
- 您关好后再观察
- 在此之前是否一次放入大量的酒品？
- 没有放入大量酒品

### Slide 7
- 酒柜故障树
- Page 8
- Internal
- 结冰结霜
- 请问是在哪个位置结冰？
- 我为您安排技术
- 人员上门检查
- .
- 操作
- 记录用户结冰位置，安排维修服务
- 不停机
- 声音问题
- 不制冷
- 报警
- 结冰结霜
- 积水漏水
- 显示异常
