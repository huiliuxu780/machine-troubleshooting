---
name: coffee-machine-milk-foam
description: Use when diagnosing or routing 咖啡机 - 奶泡问题 from the enterprise troubleshooting source flow.
entry_keywords: ["咖啡机", "奶泡问题", "奶泡", "奶泡效果不好", "不出奶泡", "牛奶泡沫不足"]
---

# 咖啡机 - 奶泡问题

## Source Scope

```yaml
source_batch: batch-03
source_file: zip-1/1/GGN_家用小电器(咖啡机)故障树_V1.1.pptx
extracted_text: source-ppts/extracted-text/zip-1_1_GGN_家用小电器_咖啡机_故障树_V1.1.md
source_slides: ["Slide 7"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `咖啡机` with symptoms matching `奶泡问题` or these source keywords: 奶泡, 奶泡效果不好, 不出奶泡, 牛奶泡沫不足.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["A30000000000", "A30BN8000000"]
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
  type: branch
  source_slide: "Slide 7"
  text: "不出热水"
  needs_source_confirmation: true
- node_id: n002
  type: action
  source_slide: "Slide 7"
  text: "打发奶泡建议使用冷藏过的全脂牛奶，您可以再试试"
  needs_source_confirmation: true
- node_id: n003
  type: branch
  source_slide: "Slide 7"
  text: "使用的是冷藏过的全脂牛奶"
  needs_source_confirmation: true
- node_id: n004
  type: action
  source_slide: "Slide 7"
  text: "可能是奶管堵塞了，建议您清洁一下奶管奶泡发生器或运行一次奶泡发生器清洁程序"
  needs_source_confirmation: true
- node_id: n005
  type: branch
  source_slide: "Slide 7"
  text: "奶管已清洁"
  needs_source_confirmation: true
- node_id: n006
  type: action
  source_slide: "Slide 7"
  text: "我为您安排工程师上门检查"
  needs_source_confirmation: true
- node_id: n007
  type: branch
  source_slide: "Slide 7"
  text: "用户接受"
  needs_source_confirmation: true
- node_id: n008
  type: action
  source_slide: "Slide 7"
  text: "用户接受再观察使用"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 咖啡机 问题"] --> B["路由命中：奶泡问题"]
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
  target_skill: coffee-machine-milk-foam
  device_type: 咖啡机
  issue_type: 奶泡问题
  dc_code: null
  action_type: dispatch
  video_required: false
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

### Slide 7
- 奶泡问题
- -
- 奶泡效果不好
- 清洁
- 不通电
- 无显示
- 不出咖啡
- 检测不到水箱
- 水
- 检测不到咖啡豆
- 异常显示
- 灯显
- 除垢
- 奶泡问题
- 奶泡效果不好
- 不出奶泡
- 不出热水
- 打发奶泡建议使用冷藏过的全脂牛奶，您可以再试试
- 使用的是冷藏过的全脂牛奶
- 可能是奶管堵塞了，建议您清洁一下奶管奶泡发生器或运行一次奶泡发生器清洁程序
- 奶管已清洁
- 我为您安排工程师上门检查
- 用户接受
- 用户接受再观察使用
