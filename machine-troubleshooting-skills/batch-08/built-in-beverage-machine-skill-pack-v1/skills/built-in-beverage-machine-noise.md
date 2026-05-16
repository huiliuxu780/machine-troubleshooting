---
name: built-in-beverage-machine-noise
description: Use when diagnosing or routing 嵌饮机 - 声音问题 from the enterprise troubleshooting source flow.
entry_keywords: ["嵌饮机", "声音问题", "声音", "噪音", "异响", "振动"]
---

# 嵌饮机 - 声音问题

## Source Scope

```yaml
source_batch: batch-08
source_file: zip-new-folder/新建文件夹/嵌饮机故障树 V_1.00.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_嵌饮机故障树_V_1.00.md
source_slides: ["Slide 2", "Slide 4", "Slide 11", "Slide 13"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `嵌饮机` with symptoms matching `声音问题` or these source keywords: 声音, 噪音, 异响, 振动.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["138400000000", "140000000000", "16B400XQ3000", "A18000000000", "A28800000000", "WBB8060B1C", "WBB8060B2C", "WBB8060C1C", "WBB8060C2C", "WBB806AC1C", "WS7060BB1C", "WS7060BC1C", "WS7061BB1C", "WS7061BC1C", "WS706SBC1C"]
action_markers:
  acc_or_phone_resolution: false
  dispatch_or_onsite: true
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
  text: "请问您听到的是什么样的声音？"
  needs_source_confirmation: true
- node_id: n002
  type: branch
  source_slide: "Slide 4"
  text: "其他声音"
  needs_source_confirmation: true
- node_id: n003
  type: branch
  source_slide: "Slide 4"
  text: "水流声"
  needs_source_confirmation: true
- node_id: n004
  type: action
  source_slide: "Slide 4"
  text: "派工"
  needs_source_confirmation: true
- node_id: n005
  type: ask
  source_slide: "Slide 4"
  text: "请问您的机器带冰水功能吗？"
  needs_source_confirmation: true
- node_id: n006
  type: branch
  source_slide: "Slide 4"
  text: "嗡嗡声"
  needs_source_confirmation: true
- node_id: n007
  type: ask
  source_slide: "Slide 4"
  text: "请问你听到的声音是几分钟响一次还是每隔几个小时"
  needs_source_confirmation: true
- node_id: n008
  type: ask
  source_slide: "Slide 4"
  text: "小时）响一次？"
  needs_source_confirmation: true
- node_id: n009
  type: branch
  source_slide: "Slide 4"
  text: "几分钟响一次"
  needs_source_confirmation: true
- node_id: n010
  type: ask
  source_slide: "Slide 11"
  text: "请问显示什么样的图标或代码？"
  needs_source_confirmation: true
- node_id: n011
  type: branch
  source_slide: "Slide 11"
  text: "其他显示"
  needs_source_confirmation: true
- node_id: n012
  type: branch
  source_slide: "Slide 11"
  text: "停水"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 嵌饮机 问题"] --> B["路由命中：声音问题"]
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
  target_skill: built-in-beverage-machine-noise
  device_type: 嵌饮机
  issue_type: 声音问题
  dc_code: null
  action_type: dispatch
  video_required: false
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

### Slide 2
- 出水不稳定（水量或大或小
- 声音问题
- 热水温度不够
- 异常显示或图标（含
- E
- 代码
- 不工作
- _
- 不通电
- 灯异常
- TDS
- 异常
- 提醒滤芯到期
- 不制冷（含不出冰水
- 异味
- 不出水
- 显示屏
- 按键异常
- 异物
- 杯满即停

### Slide 4
- 声音问题
- Internal
- 为保持水管的清洁，机器在待机状态下，每隔
- 4
- 小时左右会自动冲洗一次，此时水泵启动时会有水流声，这是正常的
- 请问您听到的是什么样的声音？
- 其他声音
- 水流声
- 派工
- 140000000000
- 请问您的机器带冰水功能吗？
- 嗡嗡声
- 机器在制水或冲洗的时候，增压泵工作的时候会发出声音，这是正常的
- 当开启冰水功能后机器压缩机工作时会有响声，这是正常现象
- 提醒：冬季如果不需要使用冰水的话，可以将这个功能关闭
- 冰水款
- 非冰水款
- 请问你听到的声音是几分钟响一次还是每隔几个小时
- 4
- 小时）响一次？
- 几分钟响一次
- 隔几个小时就响一次
- 为保持水管的清洁，机器在待机状态下
- 每隔

### Slide 11
- 异常显示或图标
- Internal
- 请问显示什么样的图标或代码？
- 其他显示
- 停水
- 请关闭电源后重启，如仍显示错误代码，我为您安排工程师上门
- 门打开的提示
- 集水盘
- 滤芯提醒
- 138400000000
- Alarm, error display is lit / sounds
- 报警，错误显示亮起
- 发出声音
- A18000000000
- 138400000000
- Alarm, error display is lit / sounds
- 报警，错误显示亮起
- 发出声音
- “进水管路停水”
- 请问家中停水了吗？
- 可能是家中停水或总阀关闭了，建议来回后或打开总阀后再观察使用
