---
name: egg-beater-whipping-abnormal
description: Use when diagnosing or routing 打蛋器 - 工作但不能正常打发 from the enterprise troubleshooting source flow.
entry_keywords: ["打蛋器", "工作但不能正常打发", "工作但不能正常打发", "不能正常打发", "搅拌"]
---

# 打蛋器 - 工作但不能正常打发

## Source Scope

```yaml
source_batch: batch-08
source_file: zip-new-folder/新建文件夹/打蛋器（已完成）V _1.0.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_打蛋器_已完成_V__1.0.md
source_slides: ["Slide 4", "Slide 5", "Slide 7", "Slide 2"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `打蛋器` with symptoms matching `工作但不能正常打发` or these source keywords: 工作但不能正常打发, 不能正常打发, 搅拌.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["111100000000", "1400H1000000", "160100000000"]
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
  source_slide: "Slide 4"
  text: "请问是某"
  needs_source_confirmation: true
- node_id: n002
  type: branch
  source_slide: "Slide 4"
  text: "一个档位不"
  needs_source_confirmation: true
- node_id: n003
  type: action
  source_slide: "Slide 4"
  text: "工作、打发桨不转、打发桨转速低、时而工作时而不工作"
  needs_source_confirmation: true
- node_id: n004
  type: action
  source_slide: "Slide 4"
  text: "您登记服务"
  needs_source_confirmation: true
- node_id: n005
  type: action
  source_slide: "Slide 4"
  text: "寄修方案：寄整机"
  needs_source_confirmation: true
- node_id: n006
  type: branch
  source_slide: "Slide 4"
  text: "不工作"
  needs_source_confirmation: true
- node_id: n007
  type: action
  source_slide: "Slide 4"
  text: "不运转"
  needs_source_confirmation: true
- node_id: n008
  type: ask
  source_slide: "Slide 5"
  text: "请问是否有外力挤压过？（排查是否是人为原因引起的"
  needs_source_confirmation: true
- node_id: n009
  type: action
  source_slide: "Slide 5"
  text: "寄修方案"
  needs_source_confirmation: true
- node_id: n010
  type: ask
  source_slide: "Slide 7"
  text: "请问是电机工作时的嗡嗡声还是其它的声音？"
  needs_source_confirmation: true
- node_id: n011
  type: branch
  source_slide: "Slide 7"
  text: "揉面钩变形"
  needs_source_confirmation: true
- node_id: n012
  type: action
  source_slide: "Slide 7"
  text: "了。如果需要更换配件我来为您登记服务"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 打蛋器 问题"] --> B["路由命中：工作但不能正常打发"]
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
  target_skill: egg-beater-whipping-abnormal
  device_type: 打蛋器
  issue_type: 工作但不能正常打发
  dc_code: null
  action_type: unknown
  video_required: false
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

### Slide 4
- 工作但不能正常打发
- 搅拌
- 请问是某
- 一个档位不
- 工作、打发桨不转、打发桨转速低、时而工作时而不工作
- 我
- 为
- 您登记服务
- -
- 寄修方案：寄整机
- 维修
- 方案
- 保内免费换整机
- 保外折旧换机
- 人为损伤折旧换机
- 根据用户描述的现象记录
- 工作但不能正常打发
- 打发桨
- 碰撞
- 晃动
- 变形
- 退桨键无法弹回
- 按下
- 不工作

### Slide 5
- 打发
- 桨
- 碰撞
- 晃动
- 变形
- 请问是否有外力挤压过？（排查是否是人为原因引起的
- 我
- 为
- 您登记服务
- 寄修方案
- 保内寄打发桨
- 搅拌桨
- 保外无需寄配件
- 维修
- 方案
- 保内免费换配件
- 保外
- 或
- 人为损伤收费
- 工作但不能正常打发
- 打发桨
- 碰撞
- 晃动
- 变形

### Slide 7
- 打发桨碰撞的声音
- 声音问题
- 工作但不能正常打发
- 打发桨
- 碰撞
- 晃动
- 变形
- 退桨键无法弹回
- 按下
- 不工作
- 不运转
- 声音问题
- 异味
- 焦糊味
- 小
- 零件松动的声音
- 电机嗡嗡声
