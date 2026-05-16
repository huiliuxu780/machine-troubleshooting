---
name: heated-blender-display-error
description: Use when diagnosing or routing 加热破壁机 - 显示异常 from the enterprise troubleshooting source flow.
entry_keywords: ["加热破壁机", "显示异常", "显示异常", "故障代码", "E代码", "E 代码", "异常显示", "显示"]
---

# 加热破壁机 - 显示异常

## Source Scope

```yaml
source_batch: batch-07
source_file: zip-new-folder/新建文件夹/加热破壁机（已完成）V _1.0.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_加热破壁机_已完成_V__1.0.md
source_slides: ["Slide 3", "Slide 4", "Slide 2", "Slide 5"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `加热破壁机` with symptoms matching `显示异常` or these source keywords: 显示异常, 故障代码, E代码, E 代码, 异常显示, 显示.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["111100000000", "11F000000000", "17E000000000", "17E000000E01", "17E000000E03", "17E000000E04", "17E000000E05", "17E000000E06", "A300M8000000", "A50100000000"]
action_markers:
  acc_or_phone_resolution: false
  dispatch_or_onsite: false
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
  text: "请您使用电吹风等小家电测试一下机器电源插座是否有电？"
  needs_source_confirmation: true
- node_id: n002
  type: action
  source_slide: "Slide 3"
  text: "建议您请专业的电工或者物业检查家中的电源"
  needs_source_confirmation: true
- node_id: n003
  type: branch
  source_slide: "Slide 3"
  text: "断电重启无效"
  needs_source_confirmation: true
- node_id: n004
  type: action
  source_slide: "Slide 3"
  text: "机器可以正常运行了，建议"
  needs_source_confirmation: true
- node_id: n005
  type: action
  source_slide: "Slide 3"
  text: "您再观察"
  needs_source_confirmation: true
- node_id: n006
  type: action
  source_slide: "Slide 3"
  text: "您登记服务"
  needs_source_confirmation: true
- node_id: n007
  type: ask
  source_slide: "Slide 3"
  text: "请问显示屏是完全黑屏还是"
  needs_source_confirmation: true
- node_id: n008
  type: ask
  source_slide: "Slide 3"
  text: "有英文数字显示或跑马灯的显示？"
  needs_source_confirmation: true
- node_id: n009
  type: branch
  source_slide: "Slide 3"
  text: "黑屏"
  needs_source_confirmation: true
- node_id: n010
  type: branch
  source_slide: "Slide 3"
  text: "口感"
  needs_source_confirmation: true
- node_id: n011
  type: action
  source_slide: "Slide 3"
  text: "建议您再观察使用"
  needs_source_confirmation: true
- node_id: n012
  type: branch
  source_slide: "Slide 3"
  text: "0120"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 加热破壁机 问题"] --> B["路由命中：显示异常"]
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
  target_skill: heated-blender-display-error
  device_type: 加热破壁机
  issue_type: 显示异常
  dc_code: null
  action_type: unknown
  video_required: false
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

### Slide 3
- 跑马灯显示
- 插座没电
- 插座有
- 电
- 请您使用电吹风等小家电测试一下机器电源插座是否有电？
- 建议您请专业的电工或者物业检查家中的电源
- 请
- 您
- 将电源插头拔掉
- 5
- 秒以上
- 再重启机器
- 断电重启恢复
- 断电重启无效
- 机器可以正常运行了，建议
- 您再观察
- 使用
- 我
- 为
- 您登记服务
- 报警
- 故障代码
- 食物溢出
- 食物糊底

### Slide 4
- E05
- E04
- 用户接受重新加热
- E03
- E06/- - - -
- 报警
- 故障代码
- 食物溢出
- 不工作
- E01
- E02
- 请问显示什么故障代码？
- 可能是料理杯未装到指定位置，建议您将电源插头拔掉，等待
- 5
- 秒后重新安装主杯并通电试机
- 这
- 是机器检测到干烧
- 或
- 糊底了。建议您将
- 主杯内食材先倒出
- 一半，加入适量清水重新通电，选择“搅拌”程序将食材搅拌均匀，再选择原热饮程序继续工作
- 已发现糊底
- 建议您再观察
- 使用

### Slide 2
- Internal
- 加热破壁机故障树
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
