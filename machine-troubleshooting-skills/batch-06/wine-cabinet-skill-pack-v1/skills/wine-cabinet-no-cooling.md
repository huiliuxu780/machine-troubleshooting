---
name: wine-cabinet-no-cooling
description: Use when diagnosing or routing 酒柜 - 不制冷 from the enterprise troubleshooting source flow.
entry_keywords: ["酒柜", "不制冷", "不制冷", "制冷差", "冷藏", "冷冻", "保鲜"]
---

# 酒柜 - 不制冷

## Source Scope

```yaml
source_batch: batch-06
source_file: zip-new-folder/新建文件夹/4.酒柜故障树_V1.0.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_4.酒柜故障树_V1.0.md
source_slides: ["Slide 5", "Slide 11", "Slide 2", "Slide 6"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `酒柜` with symptoms matching `不制冷` or these source keywords: 不制冷, 制冷差, 冷藏, 冷冻, 保鲜.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["111100000000", "126000000000", "126100000000", "131500000000", "1384V9000000", "160100X44000", "160100X51000", "160100X84000", "17O700000000", "17X100000000", "B2C200000000"]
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
  source_slide: "Slide 5"
  text: "请问您的酒柜是调档位的还是直接调节温度的？"
  needs_source_confirmation: true
- node_id: n002
  type: branch
  source_slide: "Slide 5"
  text: "调档位的"
  needs_source_confirmation: true
- node_id: n003
  type: branch
  source_slide: "Slide 5"
  text: "调温度的"
  needs_source_confirmation: true
- node_id: n004
  type: action
  source_slide: "Slide 5"
  text: "建议您把温度稍微调低后再观察一段时间"
  needs_source_confirmation: true
- node_id: n005
  type: branch
  source_slide: "Slide 5"
  text: "调至较高档位"
  needs_source_confirmation: true
- node_id: n006
  type: action
  source_slide: "Slide 5"
  text: "请您把档位调高再观察一段时间，档位越高，温度越低"
  needs_source_confirmation: true
- node_id: n007
  type: branch
  source_slide: "Slide 5"
  text: "ACC"
  needs_source_confirmation: true
- node_id: n008
  type: action
  source_slide: "Slide 5"
  text: "派工"
  needs_source_confirmation: true
- node_id: n009
  type: ask
  source_slide: "Slide 11"
  text: "请问酒柜的显示屏亮吗？"
  needs_source_confirmation: true
- node_id: n010
  type: branch
  source_slide: "Slide 11"
  text: "、显示屏不亮"
  needs_source_confirmation: true
- node_id: n011
  type: branch
  source_slide: "Slide 11"
  text: "、无显示屏"
  needs_source_confirmation: true
- node_id: n012
  type: ask
  source_slide: "Slide 11"
  text: "请您按一下酒柜上的总电源开关（如图），观察照明灯是否会亮？"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 酒柜 问题"] --> B["路由命中：不制冷"]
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
  target_skill: wine-cabinet-no-cooling
  device_type: 酒柜
  issue_type: 不制冷
  dc_code: null
  action_type: dispatch
  video_required: false
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

### Slide 5
- 酒柜故障树
- Page 6
- Internal
- 不
- 制冷（通电
- 请问您的酒柜是调档位的还是直接调节温度的？
- 调档位的
- 调温度的
- 建议您把温度稍微调低后再观察一段时间
- 提醒
- 上藏酒区温度设置范围通常为
- 8-22
- 度左右，下藏酒区温度设置范围通常为
- 5-22
- 度左右
- 当环境温度低于
- 16
- 时，机器可能不启动
- 酒柜适用的温度带通常是温带，亚热带、热带（正
- 16
- 度到正
- 43
- 度之间
- 不

### Slide 11
- 酒柜故障树
- Page 11
- Internal
- 照明灯不亮
- 请问酒柜的显示屏亮吗？
- 1
- 、显示屏不亮
- 2
- 、无显示屏
- 请您按一下酒柜上的总电源开关（如图），观察照明灯是否会亮？
- 照明灯不亮
- 照明灯亮
- 可能是不小心关闭了电源开关，建议您再观察使用
- 您有检查电源插座有电吗？可以用手机充电器或吹风试一下
- 插座有电
- 插座
- 没有电
- 建议您找专业
- 电工检查一下
- 家里电路情况
- 显示屏亮
- 请您再按一下照明灯开关（如照明开关在门框上方的可以来回拨动一下
- 再检查照明灯是否会亮（开关位置如图
- 拨动照明开关灯不亮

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
