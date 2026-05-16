---
name: dryer-button-problem
description: Use when diagnosing or routing 干衣机 - 按键问题 from the enterprise troubleshooting source flow.
entry_keywords: ["干衣机", "按键问题", "按键", "触摸", "面板"]
---

# 干衣机 - 按键问题

## Source Scope

```yaml
source_batch: batch-06
source_file: zip-new-folder/新建文件夹/6.干衣机故障树_V1.0.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_6.干衣机故障树_V1.0.md
source_slides: ["Slide 10", "Slide 2", "Slide 3", "Slide 7"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `干衣机` with symptoms matching `按键问题` or these source keywords: 按键, 触摸, 面板.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["111100000000", "11A200000000", "140000000000", "144000000000", "1500H8000000", "17F000000000", "A1X100000000"]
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
  source_slide: "Slide 10"
  text: "请问所有按键都没反应还是个别按键？"
  needs_source_confirmation: true
- node_id: n002
  type: branch
  source_slide: "Slide 10"
  text: "按键无法应"
  needs_source_confirmation: true
- node_id: n003
  type: branch
  source_slide: "Slide 10"
  text: "洗衣机童锁及控制面板汇总"
  needs_source_confirmation: true
- node_id: n004
  type: action
  source_slide: "Slide 10"
  text: "我为您安排工程师上门检查"
  needs_source_confirmation: true
- node_id: n005
  type: action
  source_slide: "Slide 10"
  text: "可能是按键表面有水渍，请您先用干抹布擦一擦，再用大拇指按一下，应该就可以正常使用了"
  needs_source_confirmation: true
- node_id: n006
  type: branch
  source_slide: "Slide 10"
  text: "不通电"
  needs_source_confirmation: true
- node_id: n007
  type: action
  source_slide: "Slide 10"
  text: "通电桶不转"
  needs_source_confirmation: true
- node_id: n008
  type: ask
  source_slide: "Slide 2"
  text: "请问机器电源插座有电吗？"
  needs_source_confirmation: true
- node_id: n009
  type: ask
  source_slide: "Slide 2"
  text: "贴士：您用家中其它电器测试插座是否通电？"
  needs_source_confirmation: true
- node_id: n010
  type: action
  source_slide: "Slide 2"
  text: "建议您找专业的电工上门检查您家的电路"
  needs_source_confirmation: true
- node_id: n011
  type: ask
  source_slide: "Slide 2"
  text: "您转一下程序旋钮，显示屏或者指示灯亮吗？"
  needs_source_confirmation: true
- node_id: n012
  type: branch
  source_slide: "Slide 3"
  text: "Internal"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 干衣机 问题"] --> B["路由命中：按键问题"]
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
  target_skill: dryer-button-problem
  device_type: 干衣机
  issue_type: 按键问题
  dc_code: null
  action_type: dispatch
  video_required: false
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

### Slide 10
- 烘干机故障树
- Page 8
- Internal
- 按键无反应
- 不灵敏
- 请问所有按键都没反应还是个别按键？
- 按键无法应
- 17F000000000-No button function
- 按键失效
- 机器可能被开启了童锁功能。取消童锁功能后就可以正常操作了
- 贴士
- 洗衣机童锁及控制面板汇总
- 我为您安排工程师上门检查
- 可能是按键表面有水渍，请您先用干抹布擦一擦，再用大拇指按一下，应该就可以正常使用了
- 1500H8000000-Operation problem: sensitivity of button / sensor
- 按键不灵
- 1500H8000000-Operation problem: sensitivity of button / sensor
- 按键不灵
- 不通电
- 通电桶不转
- 不烘干、烘干效果差
- 烘干时间异常、运行几分钟就结束
- 声音问题
- 异常显示或图标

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
