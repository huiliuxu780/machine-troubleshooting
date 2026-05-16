---
name: dryer-display-error
description: Use when diagnosing or routing 干衣机 - 显示异常 from the enterprise troubleshooting source flow.
entry_keywords: ["干衣机", "显示异常", "显示异常", "故障代码", "E代码", "E 代码", "异常显示", "显示"]
---

# 干衣机 - 显示异常

## Source Scope

```yaml
source_batch: batch-06
source_file: zip-new-folder/新建文件夹/6.干衣机故障树_V1.0.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_6.干衣机故障树_V1.0.md
source_slides: ["Slide 8", "Slide 2", "Slide 3", "Slide 7"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `干衣机` with symptoms matching `显示异常` or these source keywords: 显示异常, 故障代码, E代码, E 代码, 异常显示, 显示.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["111100000000", "11A200000000", "140000000000", "144000000000", "170000000000", "A1X100000000"]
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
  []
```

Reference files are linked for traceability. XLSX files and many PDFs have extracted Markdown under `source-ppts/extracted-references/`; PNG files may be metadata-only. Code meanings still require business validation before production use.

## Source-Derived Decision Nodes

```yaml
decision_nodes:
- node_id: n001
  type: ask
  source_slide: "Slide 8"
  text: "请问显示什么图标或代码？"
  needs_source_confirmation: true
- node_id: n002
  type: branch
  source_slide: "Slide 8"
  text: "错误代码"
  needs_source_confirmation: true
- node_id: n003
  type: action
  source_slide: "Slide 8"
  text: "这是显示屏按键锁，防止误操作。请您不用担心"
  needs_source_confirmation: true
- node_id: n004
  type: branch
  source_slide: "Slide 8"
  text: "烘干机清洁绒毛收集器"
  needs_source_confirmation: true
- node_id: n005
  type: action
  source_slide: "Slide 8"
  text: "跳转到“显示"
  needs_source_confirmation: true
- node_id: n006
  type: ask
  source_slide: "Slide 8"
  text: "提醒：如果用户告知安装了冷凝排水管，需要检查排水管是否堵塞，并冲洗软管"
  needs_source_confirmation: true
- node_id: n007
  type: branch
  source_slide: "Slide 8"
  text: "不通电"
  needs_source_confirmation: true
- node_id: n008
  type: action
  source_slide: "Slide 8"
  text: "通电桶不转"
  needs_source_confirmation: true
- node_id: n009
  type: action
  source_slide: "Slide 8"
  text: "建议断电"
  needs_source_confirmation: true
- node_id: n010
  type: action
  source_slide: "Slide 8"
  text: "分钟，重新启动再观察，如果依然显示安排上门检查"
  needs_source_confirmation: true
- node_id: n011
  type: ask
  source_slide: "Slide 8"
  text: "确认内外排，内排时确认黑塞子有无掉落"
  needs_source_confirmation: true
- node_id: n012
  type: branch
  source_slide: "Slide 8"
  text: "2."
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 干衣机 问题"] --> B["路由命中：显示异常"]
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
  target_skill: dryer-display-error
  device_type: 干衣机
  issue_type: 显示异常
  dc_code: null
  action_type: dispatch
  video_required: false
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

### Slide 8
- 烘干机故障树
- Page 7
- Internal
- 异常显示或图标
- 请问显示什么图标或代码？
- 170000000000-/Error code / error display / signal/Other error code, error signal appears on the display
- 错误代码
- 这是显示屏按键锁，防止误操作。请您不用担心
- 这是机器的休眠模式，您按下任意按键或选择程序就退出休眠模式
- wiki
- 干衣机自动休眠与自动关机功能
- 这是热能交换器自动清洗的意思
- 提醒：在显示过程中，不要取出冷凝水盒
- 这是提醒您需要清洁绒毛收集器或热交换器
- Wiki
- 烘干机清洁绒毛收集器
- 跳转到“显示
- E
- 开头的故障代码”
- 这是冷凝水盒满的意思，您及时清空就可以了
- 提醒：如果用户告知安装了冷凝排水管，需要检查排水管是否堵塞，并冲洗软管
- 不通电
- 通电桶不转
- 不烘干、烘干效果差

### Slide 2
- Internal
- 不通电
- 不通电
- 通电桶不转
- 不烘干、烘干效果差
- 烘干时间异常、运行几分钟就结束
- 声音问题
- 异常显示或图标
- 按键无反应
- 不灵敏
- 衣物有褶皱
- 衣物变形变色
- 漏水
- 请问机器电源插座有电吗？
- 贴士：您用家中其它电器测试插座是否通电？
- 建议您找专业的电工上门检查您家的电路
- 您转一下程序旋钮，显示屏或者指示灯亮吗？
- 可能是程序未选择，所以机器不工作。您放心使用
- 我为您安排工程师上门检查
- 电源、插座没电
- 电源、插座有电
- 显示屏
- 指示灯亮
- 显示屏

### Slide 3
- 烘干机故障树
- Page 3
- Internal
- 通电桶不转
- 请问是一开始桶不转，还是工作到一半桶不转？
- 诊断代码
- A1X100000000
- 请您把机门往里推到位，按一下开始键看机器内桶能转吗？
- 请问机器有电吗？显示屏有没有异常显示？
- 建议您继续观察使用
- 请问显示屏有异常显示吗？
- 跳转“不通电”报修
- 跳转“异常显示或图标”报修
- 我为您安排工程师上门检查
- 跳转“异常显示或图标”报修
- 我为您安排工程师上门检查
- 一开始桶不转
