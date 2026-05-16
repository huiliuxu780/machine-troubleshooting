---
name: cookit-pairing-connection
description: Use when diagnosing or routing Cookit 智能烹饪机 - 配对/连接问题 from the enterprise troubleshooting source flow.
entry_keywords: ["Cookit 智能烹饪机", "配对/连接问题", "配对", "连接", "联网", "无法连接", "wifi", "WiFi"]
---

# Cookit 智能烹饪机 - 配对/连接问题

## Source Scope

```yaml
source_batch: batch-07
source_file: zip-new-folder/新建文件夹/Cookit智能烹饪机_1.0.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_Cookit智能烹饪机_1.0.md
source_slides: ["Slide 2", "Slide 3", "Slide 4", "Slide 5"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `Cookit 智能烹饪机` with symptoms matching `配对/连接问题` or these source keywords: 配对, 连接, 联网, 无法连接, wifi, WiFi, 离线, 掉线.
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
  source_slide: "Slide 3"
  text: "请您使用电吹风等小家电测试一下机器电源插座是否有电？"
  needs_source_confirmation: true
- node_id: n002
  type: action
  source_slide: "Slide 3"
  text: "建议您请专业的电工或者物业检查家中的电源"
  needs_source_confirmation: true
- node_id: n003
  type: action
  source_slide: "Slide 3"
  text: "您登记服务"
  needs_source_confirmation: true
- node_id: n004
  type: branch
  source_slide: "Slide 3"
  text: "连接问题"
  needs_source_confirmation: true
- node_id: n005
  type: action
  source_slide: "Slide 3"
  text: "寄修方案：寄整机"
  needs_source_confirmation: true
- node_id: n006
  type: ask
  source_slide: "Slide 4"
  text: "请问显示什么故障代码？"
  needs_source_confirmation: true
- node_id: n007
  type: action
  source_slide: "Slide 4"
  text: "建议"
  needs_source_confirmation: true
- node_id: n008
  type: branch
  source_slide: "Slide 4"
  text: "到锅内温度过高。机器不可用于油炸"
  needs_source_confirmation: true
- node_id: n009
  type: action
  source_slide: "Slide 4"
  text: "建议待机"
  needs_source_confirmation: true
- node_id: n010
  type: ask
  source_slide: "Slide 4"
  text: "提醒用户对照位置检查，有二张照片足够，一张是传感器有没有食物，第二张是看底部探针有没有脏"
  needs_source_confirmation: true
- node_id: n011
  type: branch
  source_slide: "Slide 4"
  text: "E2205"
  needs_source_confirmation: true
- node_id: n012
  type: action
  source_slide: "Slide 4"
  text: "建议您将电源插头拔掉，等待"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 Cookit 智能烹饪机 问题"] --> B["路由命中：配对/连接问题"]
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
  target_skill: cookit-pairing-connection
  device_type: Cookit 智能烹饪机
  issue_type: 配对/连接问题
  dc_code: null
  action_type: unknown
  video_required: false
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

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
- 然后将
- 机器
- 重新连接到电源
- 再次
- 开启
- 11F000000000
- 显示异常

### Slide 4
- E2401
- E2203
- E2201
- E6006
- E6004
- 请问显示什么故障代码？
- 表示电机温度过高，因此会出于安全原因自动关闭。出现该情况后，需要等待大约半小时，直到电机再次冷却。之后
- Cookit
- 可以恢复正常
- 运行
- .
- 这
- 表示
- 由于短时间内出现电流过载，电机发生过载
- 建议
- 1.
- 将食材从主锅中
