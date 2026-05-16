---
name: electric-water-heater-water-output
description: Use when diagnosing or routing 电热水器 - 水路/出水问题 from the enterprise troubleshooting source flow.
entry_keywords: ["电热水器", "水路/出水问题", "出水", "不出水", "水量", "水压", "进水", "排水"]
---

# 电热水器 - 水路/出水问题

## Source Scope

```yaml
source_batch: batch-09
source_file: zip-new-folder/新建文件夹/电热水器_V1.0.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_电热水器_V1.0.md
source_slides: ["Slide 8", "Slide 6", "Slide 7", "Slide 16"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `电热水器` with symptoms matching `水路/出水问题` or these source keywords: 出水, 不出水, 水量, 水压, 进水, 排水.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["A30300000000", "A303U2000000", "A50100000000"]
action_markers:
  acc_or_phone_resolution: false
  dispatch_or_onsite: true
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
  type: ask
  source_slide: "Slide 8"
  text: "请问漏水位置在哪里？"
  needs_source_confirmation: true
- node_id: n002
  type: branch
  source_slide: "Slide 8"
  text: "泄压阀漏水"
  needs_source_confirmation: true
- node_id: n003
  type: ask
  source_slide: "Slide 8"
  text: "您看一下泄压阀是滴水还是水流不断？"
  needs_source_confirmation: true
- node_id: n004
  type: branch
  source_slide: "Slide 8"
  text: "滴水"
  needs_source_confirmation: true
- node_id: n005
  type: action
  source_slide: "Slide 8"
  text: "请您关闭机器进水阀门，我为您安排技术人员上门检查"
  needs_source_confirmation: true
- node_id: n006
  type: branch
  source_slide: "Slide 8"
  text: "操作"
  needs_source_confirmation: true
- node_id: n007
  type: action
  source_slide: "Slide 8"
  text: "派工并记录具体漏水位置"
  needs_source_confirmation: true
- node_id: n008
  type: ask
  source_slide: "Slide 8"
  text: "请问在机身左侧还是右侧漏水？"
  needs_source_confirmation: true
- node_id: n009
  type: branch
  source_slide: "Slide 8"
  text: "提醒"
  needs_source_confirmation: true
- node_id: n010
  type: action
  source_slide: "Slide 8"
  text: "自来水压力过大时，会一直滴水，建议用户优先联系"
  needs_source_confirmation: true
- node_id: n011
  type: ask
  source_slide: "Slide 6"
  text: "请问电热水器有没有加热到"
  needs_source_confirmation: true
- node_id: n012
  type: branch
  source_slide: "Slide 6"
  text: "60"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 电热水器 问题"] --> B["路由命中：水路/出水问题"]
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
  target_skill: electric-water-heater-water-output
  device_type: 电热水器
  issue_type: 水路/出水问题
  dc_code: null
  action_type: dispatch
  video_required: false
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

### Slide 8
- 请问漏水位置在哪里？
- 泄压阀漏水
- 机身漏水
- 您看一下泄压阀是滴水还是水流不断？
- 滴水
- 水流不断
- 您不用担心，当内胆压力或自来水压力过大时，都会通过泄压阀排水降压
- 请您关闭机器进水阀门，我为您安排技术人员上门检查
- 操作
- 派工并记录具体漏水位置
- 请问在机身左侧还是右侧漏水？
- 提醒
- 内部压力降低或热水被使用后泄压阀会停止滴水；
- 自来水压力过大时，会一直滴水，建议用户优先联系
- 自来水公司或物业
- 电热水器故障
- 机器水路连接处漏水
- 不加热
- 热水出水时间短
- 出水量小
- 水压低
- 漏水
- 异常显示
- 故障代码

### Slide 6
- 请问电热水器有没有加热到
- 60
- 度以上
- ？
- 没有加热到
- 60
- 度以上
- 出水时间主要受容积大小、进水水温、出水水温、花洒流量等影响
- 提醒
- 冬季自来水水温低，对水温要求又比较高，相较其它季节出水时间会短一些
- 实际出水时间与理论时间偏差小
- 实际出水时间与理论时间偏差大
- 出水时间会受机器容积、设定水温、进水温度、出水温度的影响
- 建议您把温度调高一点，达到温度以后您再使用观察一下
- 我为您安排技术
- 人员上门检查
- 提醒
- 用户强烈要求告知具体出水时间，可据用户的回答用公式估算出理论值：可点击
- 《
- 热水器出水时间计算公式表
- 》
- 已加热到
- 60
- 度以上

### Slide 7
- 电热水器故障
- 热水小
- 冷热水都小
- 请您检查冷水角阀和热水角阀有没有完全打开？
- 阀门已完全打开
- 阀门未完全打开
- 阀门未完全打开是会影响到出水量，请您稍后将阀门全部打开再观察使用
- 我为您安排技术人员上门检查
- 请您检查进水阀门是否完全打开
- 冷水小
- 请问是冷水出水量小还是热水？
- 请检查家中的水压，如果家里水压偏低，会出现这种情况
- 水压正常
- 我为您安排技术人员上门检查
- 请您检查冷水角阀和热水角阀有没有完全打开？
- 阀门已完全打开
- 可能是花洒或水龙头出水口处有异物堵住，建议您稍后清洁再观察使用
