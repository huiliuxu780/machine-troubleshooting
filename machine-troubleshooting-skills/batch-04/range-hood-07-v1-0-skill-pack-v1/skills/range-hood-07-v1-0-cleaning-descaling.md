---
name: range-hood-07-v1-0-cleaning-descaling
description: Use when diagnosing or routing 吸油烟机 - 清洁/除垢 from the enterprise troubleshooting source flow.
entry_keywords: ["吸油烟机", "清洁/除垢", "清洁", "除垢", "钙化", "油污"]
---

# 吸油烟机 - 清洁/除垢

## Source Scope

```yaml
source_batch: batch-04
source_file: zip-new-folder/新建文件夹/07-吸油烟机故障树_V1.0.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_07-吸油烟机故障树_V1.0.md
source_slides: ["Slide 2", "Slide 3", "Slide 8", "Slide 9"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `吸油烟机` with symptoms matching `清洁/除垢` or these source keywords: 清洁, 除垢, 钙化, 油污.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["140000000000", "17O000000000", "17O700000000", "30300000000", "B30300000000", "B5X100000000", "DWE99BN80W", "LC87FA951W", "LC88EN951W", "LC88FN950W", "LC88FN95SW", "LC89EN955W"]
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
  type: branch
  source_slide: "Slide 2"
  text: "滤网有积油"
  needs_source_confirmation: true
- node_id: n002
  type: ask
  source_slide: "Slide 2"
  text: "请您看一下滤油网上是否有积油？"
  needs_source_confirmation: true
- node_id: n003
  type: action
  source_slide: "Slide 2"
  text: "我为您安排技术人员上门检查"
  needs_source_confirmation: true
- node_id: n004
  type: action
  source_slide: "Slide 2"
  text: "滤网油污太多，会导致烟机吸力减弱，建议您将滤网（导烟板）拆下清洗后再使用观察"
  needs_source_confirmation: true
- node_id: n005
  type: branch
  source_slide: "Slide 3"
  text: "清理无效"
  needs_source_confirmation: true
- node_id: n006
  type: action
  source_slide: "Slide 3"
  text: "不规则运转声音"
  needs_source_confirmation: true
- node_id: n007
  type: ask
  source_slide: "Slide 3"
  text: "请问是类似“呼呼”的风声吗？"
  needs_source_confirmation: true
- node_id: n008
  type: ask
  source_slide: "Slide 3"
  text: "请问机器是新买的还是使用了一段时间？"
  needs_source_confirmation: true
- node_id: n009
  type: branch
  source_slide: "Slide 3"
  text: "提醒"
  needs_source_confirmation: true
- node_id: n010
  type: branch
  source_slide: "Slide 3"
  text: "个月以内算新机"
  needs_source_confirmation: true
- node_id: n011
  type: action
  source_slide: "Slide 3"
  text: "档位越高，风机转速越高，风量越大，两者叠加起来，声音就更大"
  needs_source_confirmation: true
- node_id: n012
  type: action
  source_slide: "Slide 3"
  text: "滤网油污太多，会导致声音变大，建议您将滤网（导烟板）拆下清洗后再使用观察。如声音还是比较大，建议对机器进行拆机清洗，到时可以联系我们"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 吸油烟机 问题"] --> B["路由命中：清洁/除垢"]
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
  target_skill: range-hood-07-v1-0-cleaning-descaling
  device_type: 吸油烟机
  issue_type: 清洁/除垢
  dc_code: null
  action_type: dispatch
  video_required: true
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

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
- 要求
- 上门清洗烟机
- 1.
- 用户不接受
- 2.
- 清理无效
- 1.
- 不规则运转声音
- 2.
- 金属碰撞的声音
- 3.
- 其他声音
- 新机
- 使用
- 12
- 个月以上
- 呼呼的风声
- 请问是类似“呼呼”的风声吗？
- 我为您安排技术人员上门检查
- 请问机器是新买的还是使用了一段时间？
- 提醒
- 12
- 个月以内算新机
- 档位越高，风机转速越高，风量越大，两者叠加起来，声音就更大

### Slide 8
- 侧吸式烟机油杯的位置，如图
- 油杯没开裂
- 油杯
- 开裂
- 油杯处漏油
- 滤油网处漏
- 油
- 其他
- 位置
- 请问是机器哪个
- 位置漏
- 油？
- 请您看一下是不是油杯开裂了？
- 建议您每次使用完机器后，用软布清洁滤油网表面，观察一段时间，看是否会漏油
- 您可以在我公司天猫店铺
- "
- 博西华电器专营
