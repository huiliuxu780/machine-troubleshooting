---
name: range-hood-07-v1-0-light-not-working
description: Use when diagnosing or routing 吸油烟机 - 照明灯不亮 from the enterprise troubleshooting source flow.
entry_keywords: ["吸油烟机", "照明灯不亮", "照明灯", "灯不亮", "灯"]
---

# 吸油烟机 - 照明灯不亮

## Source Scope

```yaml
source_batch: batch-04
source_file: zip-new-folder/新建文件夹/07-吸油烟机故障树_V1.0.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_07-吸油烟机故障树_V1.0.md
source_slides: ["Slide 9", "Slide 1", "Slide 2", "Slide 3"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `吸油烟机` with symptoms matching `照明灯不亮` or these source keywords: 照明灯, 灯不亮, 灯.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["140000000000", "17O000000000", "17O700000000", "30300000000", "B30300000000"]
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
  []
```

Reference files are linked for traceability. XLSX files and many PDFs have extracted Markdown under `source-ppts/extracted-references/`; PNG files may be metadata-only. Code meanings still require business validation before production use.

## Source-Derived Decision Nodes

```yaml
decision_nodes:
- node_id: n001
  type: ask
  source_slide: "Slide 9"
  text: "请问照明灯出现了什么问题？"
  needs_source_confirmation: true
- node_id: n002
  type: branch
  source_slide: "Slide 9"
  text: "1."
  needs_source_confirmation: true
- node_id: n003
  type: branch
  source_slide: "Slide 9"
  text: "无法关闭"
  needs_source_confirmation: true
- node_id: n004
  type: action
  source_slide: "Slide 9"
  text: "您可以去当地的服务中心购买新灯泡更换后试一试，或者安排技术人员上门检查"
  needs_source_confirmation: true
- node_id: n005
  type: action
  source_slide: "Slide 9"
  text: "我为您安排技术人员上门检查"
  needs_source_confirmation: true
- node_id: n006
  type: ask
  source_slide: "Slide 9"
  text: "请问照明灯是灯泡式的吗？（如图"
  needs_source_confirmation: true
- node_id: n007
  type: ask
  source_slide: "Slide 9"
  text: "请问有几个灯出现了问题？"
  needs_source_confirmation: true
- node_id: n008
  type: branch
  source_slide: "Slide 9"
  text: "拆灯泡方法"
  needs_source_confirmation: true
- node_id: n009
  type: branch
  source_slide: "Slide 9"
  text: "用一字起从缝隙处将灯泡撬起即可更换"
  needs_source_confirmation: true
- node_id: n010
  type: action
  source_slide: "Slide 9"
  text: "如果用户仍不清楚，可以建议用户在购买配件时询问中心工作人员"
  needs_source_confirmation: true
- node_id: n011
  type: ask
  source_slide: "Slide 9"
  text: "按 照明灯按键，观察一下亮度是否有变化"
  needs_source_confirmation: true
- node_id: n012
  type: branch
  source_slide: "Slide 9"
  text: "照明灯恢复正常"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 吸油烟机 问题"] --> B["路由命中：照明灯不亮"]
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
  target_skill: range-hood-07-v1-0-light-not-working
  device_type: 吸油烟机
  issue_type: 照明灯不亮
  dc_code: null
  action_type: dispatch
  video_required: true
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

### Slide 9
- 灯泡
- 其他灯
- 灯不亮
- 请问照明灯出现了什么问题？
- 1.
- 闪烁
- 2.
- 自动打开
- 3.
- 无法关闭
- 您可以去当地的服务中心购买新灯泡更换后试一试，或者安排技术人员上门检查
- 我为您安排技术人员上门检查
- 请问照明灯是灯泡式的吗？（如图
- 请问有几个灯出现了问题？
- 拆灯泡方法
- 用一字起从缝隙处将灯泡撬起即可更换
- 如果用户仍不清楚，可以建议用户在购买配件时询问中心工作人员
- 沿着这里撬开
- 照明灯异常
- 17O000000000
- Problems with
- lighting
- 照明灯问题
- 吸力不足

### Slide 1
- 吸油烟机故障树
- 声音问题
- 不工作
- 不通电
- 通电
- 吸力不足
- 漏油
- 显示异常
- 无法
- 联动
- 油烟倒灌
- 照明灯异常
- 按键无反应
- 自动开机或者自动关机
- 其他问题

### Slide 2
- 吸力不足
- 滤网无积油
- 滤网有积油
- 请您看一下滤油网上是否有积油？
- 我为您安排技术人员上门检查
- 滤网油污太多，会导致烟机吸力减弱，建议您将滤网（导烟板）拆下清洗后再使用观察
- B30300000000
- Suction
- problem
- 吸力问题
- 提醒
- 侧
- 吸式吸油烟机的滤网无法拆下来，直接清洗导烟板即可。详情可查看
- 吸油烟机滤网的相关口径（拆卸、加装、数量
- 吸力不足
- 声音问题
- 不工作
- 油烟倒灌
- 漏油
- 显示异常
- 照明灯异常
- 按键无反应
- 无法联动
- 自动开启

### Slide 3
