---
name: cookit-noise
description: Use when diagnosing or routing Cookit 智能烹饪机 - 声音问题 from the enterprise troubleshooting source flow.
entry_keywords: ["Cookit 智能烹饪机", "声音问题", "声音", "噪音", "异响", "振动"]
---

# Cookit 智能烹饪机 - 声音问题

## Source Scope

```yaml
source_batch: batch-07
source_file: zip-new-folder/新建文件夹/Cookit智能烹饪机_1.0.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_Cookit智能烹饪机_1.0.md
source_slides: ["Slide 5", "Slide 2", "Slide 3", "Slide 4"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `Cookit 智能烹饪机` with symptoms matching `声音问题` or these source keywords: 声音, 噪音, 异响, 振动.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["111100000000", "11F000000000", "131500000000", "140000000000", "17E000000000", "17E000000AE7", "17E000000AE8", "17E000000AF2", "17E000000AF5", "17E000000AF7", "MCC9555FWC"]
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
  source_slide: "Slide 5"
  text: "请问您听得到的是什么样的异响呢？"
  needs_source_confirmation: true
- node_id: n002
  type: action
  source_slide: "Slide 5"
  text: "如果使用双联打发头处理糖霜或面粉等食材，可能会影响其旋转功能。摩擦增加会引起吱吱的响声"
  needs_source_confirmation: true
- node_id: n003
  type: action
  source_slide: "Slide 5"
  text: "建议您在"
  needs_source_confirmation: true
- node_id: n004
  type: action
  source_slide: "Slide 5"
  text: "我为您登记服务"
  needs_source_confirmation: true
- node_id: n005
  type: branch
  source_slide: "Slide 5"
  text: "其他响声或振动"
  needs_source_confirmation: true
- node_id: n006
  type: action
  source_slide: "Slide 5"
  text: "建议"
  needs_source_confirmation: true
- node_id: n007
  type: branch
  source_slide: "Slide 5"
  text: "不工作"
  needs_source_confirmation: true
- node_id: n008
  type: action
  source_slide: "Slide 5"
  text: "寄修方案：寄整机"
  needs_source_confirmation: true
- node_id: n009
  type: ask
  source_slide: "Slide 3"
  text: "请您使用电吹风等小家电测试一下机器电源插座是否有电？"
  needs_source_confirmation: true
- node_id: n010
  type: action
  source_slide: "Slide 3"
  text: "建议您请专业的电工或者物业检查家中的电源"
  needs_source_confirmation: true
- node_id: n011
  type: action
  source_slide: "Slide 3"
  text: "您登记服务"
  needs_source_confirmation: true
- node_id: n012
  type: branch
  source_slide: "Slide 3"
  text: "连接问题"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 Cookit 智能烹饪机 问题"] --> B["路由命中：声音问题"]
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
  target_skill: cookit-noise
  device_type: Cookit 智能烹饪机
  issue_type: 声音问题
  dc_code: null
  action_type: unknown
  video_required: false
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

### Slide 5
- 搅拌时
- 的吱吱声
- 机器工作时有振动
- 请问您听得到的是什么样的异响呢？
- 如果使用双联打发头处理糖霜或面粉等食材，可能会影响其旋转功能。摩擦增加会引起吱吱的响声
- 建议您在
- 每次
- 使用后
- 手动
- 将其彻底清洁，或放入洗碗机进行清洁。下次使用时，就不会出现这种噪音了
- 我为您登记服务
- 机器
- 揉面团或高速切碎大块食物
- 的
- 过程中可能会发生振动
- 这是正常的
- 其他响声或振动
- 建议
- 1.
- 将机器放置在干净、平稳的台面。同时
- 2.
- 通常面团处理最大量为
- 1.5
- 公斤

### Slide 2
- Internal
- 多功能料理烹饪
- 机
- 02
- S
- ample
- T
- e
- x
- t
- 0
- 2
- 03
- S
- ample
- T
- e
- x
- t
- 03
- 04
- S
- ample
- T

### Slide 3
- 插座没电
- 插座有
- 电
- 请您使用电吹风等小家电测试一下机器电源插座是否有电？
- 建议您请专业的电工或者物业检查家中的电源
- 断电重启无效
- 我
- 为
- 您登记服务
- 可能是
- 软件的偶发问题所致
- 请
- 您
- 将电源
- 拔下至少
- 30
- 秒
