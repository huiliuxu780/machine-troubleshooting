---
name: vacuum-cleaner-not-working
description: Use when diagnosing or routing 吸尘器 - 不工作 from the enterprise troubleshooting source flow.
entry_keywords: ["吸尘器", "不工作", "不工作", "不启动", "通电不工作", "无法启动"]
---

# 吸尘器 - 不工作

## Source Scope

```yaml
source_batch: batch-07
source_file: zip-new-folder/新建文件夹/吸尘器 V _1.0.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_吸尘器_V__1.0.md
source_slides: ["Slide 2", "Slide 3", "Slide 4", "Slide 5"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `吸尘器` with symptoms matching `不工作` or these source keywords: 不工作, 不启动, 通电不工作, 无法启动.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["140000000000", "17X000000000", "A30000000000"]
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
  source_slide: "Slide 3"
  text: "机身、把手或者电池处是否都对接好了"
  needs_source_confirmation: true
- node_id: n002
  type: branch
  source_slide: "Slide 3"
  text: "盒满"
  needs_source_confirmation: true
- node_id: n003
  type: action
  source_slide: "Slide 3"
  text: "了可能会导致机器不工作，建议"
  needs_source_confirmation: true
- node_id: n004
  type: ask
  source_slide: "Slide 3"
  text: "请问机器是完全没有反映还是工作了一分钟左右就停了？"
  needs_source_confirmation: true
- node_id: n005
  type: action
  source_slide: "Slide 3"
  text: "转至“无法充电”"
  needs_source_confirmation: true
- node_id: n006
  type: action
  source_slide: "Slide 3"
  text: "您登记服务"
  needs_source_confirmation: true
- node_id: n007
  type: action
  source_slide: "Slide 3"
  text: "寄修方案：寄主"
  needs_source_confirmation: true
- node_id: n008
  type: ask
  source_slide: "Slide 4"
  text: "请问您是觉得声音比以前大还是出现了其他异响？"
  needs_source_confirmation: true
- node_id: n009
  type: ask
  source_slide: "Slide 4"
  text: "如确认是尖锐"
  needs_source_confirmation: true
- node_id: n010
  type: action
  source_slide: "Slide 4"
  text: "碰撞的声音，则派工"
  needs_source_confirmation: true
- node_id: n011
  type: branch
  source_slide: "Slide 4"
  text: "吸尘器"
  needs_source_confirmation: true
- node_id: n012
  type: action
  source_slide: "Slide 4"
  text: "被毛发缠绕，建议您清理可能是尘盒满，或者地刷一下"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 吸尘器 问题"] --> B["路由命中：不工作"]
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
  target_skill: vacuum-cleaner-not-working
  device_type: 吸尘器
  issue_type: 不工作
  dc_code: null
  action_type: dispatch
  video_required: false
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

### Slide 2
- 吸尘器故障树
- _
- 无线（手持
- 立式）吸尘器
- BCH….CN
- BBH….CN
- 不工作
- 声音问题
- 吸力不好
- 工作时间短
- 无法充电
- BBS….CN
- 手持式
- 立式
- 立式

### Slide 3
- 尘盒清洁方法
- 1.
- 取出尘盒（尘盒侧面的按钮按下即可取出）；
- 2.
- 清空内部的杂物；
- 3.
- 尘盒可以用水冲洗，但必须晾干
- 未接
- 好
- 您先检查一下
- 机身、把手或者电池处是否都对接好了
- 请
- 您重新组装一下，听到“咔哒”声就表示接口已经卡到位了
- 如果尘
- 盒满
- 了可能会导致机器不工作，建议
- 您清洁尘盒
- 都已安装到位
- 吸尘器故障树
- _
- 无线
- 手持
- 立式
- 吸尘器

### Slide 4
- 请问您是觉得声音比以前大还是出现了其他异响？
- 如确认是尖锐
- 碰撞的声音，则派工
- 您不用担心，电机工作时会产生嗡嗡声，档速不同，声音大小也会不同
- 比之前使用的时候大
- 尘盒清洁方法
- 1.
- 取出尘盒（尘盒侧面的按钮按下即可取出）；
- 2.
- 清空内部的杂物；
- 3.
- 尘盒可以用水冲洗，但必须晾干
- 第一次
- 不接受
- 吸尘器故障树
- _
- 无线
- 手持
- 立式
- 吸尘器
- 被毛发缠绕，建议您清理可能是尘盒满，或者地刷一下
- 出现其他异响
- 声音问题
- 吸力不好

### Slide 5
