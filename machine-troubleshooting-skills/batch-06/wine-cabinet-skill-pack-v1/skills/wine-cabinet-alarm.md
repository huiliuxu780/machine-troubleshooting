---
name: wine-cabinet-alarm
description: Use when diagnosing or routing 酒柜 - 报警 from the enterprise troubleshooting source flow.
entry_keywords: ["酒柜", "报警", "报警", "蜂鸣", "提示音"]
---

# 酒柜 - 报警

## Source Scope

```yaml
source_batch: batch-06
source_file: zip-new-folder/新建文件夹/4.酒柜故障树_V1.0.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_4.酒柜故障树_V1.0.md
source_slides: ["Slide 6", "Slide 2", "Slide 7", "Slide 8"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `酒柜` with symptoms matching `报警` or these source keywords: 报警, 蜂鸣, 提示音.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["126000000000", "131500000000", "1384V9000000", "160100X44000", "17X100000000", "A12200000000", "A50100000000", "B2C200000000", "B42000000000"]
action_markers:
  acc_or_phone_resolution: true
  dispatch_or_onsite: true
  transfer_or_specialist: false
  video_required_or_mentioned: false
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
  source_slide: "Slide 6"
  text: "请问显示屏 上“报警”字符是否亮起？"
  needs_source_confirmation: true
- node_id: n002
  type: action
  source_slide: "Slide 6"
  text: "我为您安排工程师上门检查"
  needs_source_confirmation: true
- node_id: n003
  type: action
  source_slide: "Slide 6"
  text: "可能是冰箱内部温度升高引起的（如“停过电”或一次放入过多待冷却的食物），建议您在观察"
  needs_source_confirmation: true
- node_id: n004
  type: branch
  source_slide: "Slide 6"
  text: "需要配件"
  needs_source_confirmation: true
- node_id: n005
  type: action
  source_slide: "Slide 6"
  text: "请您拔掉电源"
  needs_source_confirmation: true
- node_id: n006
  type: action
  source_slide: "Slide 6"
  text: "分钟后重新通电，再观察一下"
  needs_source_confirmation: true
- node_id: n007
  type: action
  source_slide: "Slide 6"
  text: "跳转“"
  needs_source_confirmation: true
- node_id: n008
  type: ask
  source_slide: "Slide 6"
  text: "请问冰箱是否为刚通电使用呢？"
  needs_source_confirmation: true
- node_id: n009
  type: action
  source_slide: "Slide 6"
  text: "这是正常的，请您放心使用"
  needs_source_confirmation: true
- node_id: n010
  type: action
  source_slide: "Slide 6"
  text: "这是门未关好的提示。请您检查一下抽屉、玻璃搁盘、食物是不是挡住关门了，重新调整把门关好即可"
  needs_source_confirmation: true
- node_id: n011
  type: branch
  source_slide: "Slide 6"
  text: "门是关好的"
  needs_source_confirmation: true
- node_id: n012
  type: action
  source_slide: "Slide 6"
  text: "重新调整把门关好即可，接受观察"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 酒柜 问题"] --> B["路由命中：报警"]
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
  target_skill: wine-cabinet-alarm
  device_type: 酒柜
  issue_type: 报警
  dc_code: null
  action_type: dispatch
  video_required: false
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

### Slide 6
- 多冰箱故障树
- _1.0
- 报警
- 请问显示屏 上“报警”字符是否亮起？
- 我为您安排工程师上门检查
- 可能是冰箱内部温度升高引起的（如“停过电”或一次放入过多待冷却的食物），建议您在观察
- 2-3
- 小时
- 需要配件
- 请您拔掉电源
- 5
- 分钟后重新通电，再观察一下
- 需要配件
- 跳转“
- 不制冷
- ”
- 制冷正常，显示正常
- 不制冷
- 请问冰箱是否为刚通电使用呢？
- 这是正常的，请您放心使用
- 冰箱刚通电时，箱内温度高于冰箱的报警温度，报警灯闪烁同时蜂鸣器发出报警声。按下报警键即可解除报警声。当箱内温度低于报警温度时，报警灯将自动熄灭
- 这是门未关好的提示。请您检查一下抽屉、玻璃搁盘、食物是不是挡住关门了，重新调整把门关好即可
- 门是关好的
- 重新调整把门关好即可，接受观察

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
