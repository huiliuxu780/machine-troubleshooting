---
name: washer-dryer-display-error
description: Use when diagnosing or routing 洗衣机/洗干一体机 - 显示异常 from the enterprise troubleshooting source flow.
entry_keywords: ["洗衣机/洗干一体机", "显示异常", "显示异常", "故障代码", "E代码", "E 代码", "异常显示", "显示"]
---

# 洗衣机/洗干一体机 - 显示异常

## Source Scope

```yaml
source_batch: batch-08
source_file: zip-new-folder/新建文件夹/壁挂式洗衣机故障树_V1.0.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_壁挂式洗衣机故障树_V1.0.md
source_slides: ["Slide 1", "Slide 4", "Slide 7", "Slide 12"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `洗衣机/洗干一体机` with symptoms matching `显示异常` or these source keywords: 显示异常, 故障代码, E代码, E 代码, 异常显示, 显示.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["130000000000", "17E000000000", "17E000000Y31", "6902Y5000000", "A18000000000", "A180X4000000"]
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
  type: branch
  source_slide: "Slide 1"
  text: "热气、白烟、焦糊味"
  needs_source_confirmation: true
- node_id: n002
  type: action
  source_slide: "Slide 1"
  text: "不工作：通电筒不转"
  needs_source_confirmation: true
- node_id: n003
  type: ask
  source_slide: "Slide 4"
  text: "请您将机器门稍微往上提一提，再往里推一下，选择棉织物（或任意程序）看一下开始图标是否闪烁"
  needs_source_confirmation: true
- node_id: n004
  type: ask
  source_slide: "Slide 4"
  text: "请您看下显示屏上有没有一把钥匙图标亮起，或者"
  needs_source_confirmation: true
- node_id: n005
  type: branch
  source_slide: "Slide 4"
  text: "代码显示"
  needs_source_confirmation: true
- node_id: n006
  type: ask
  source_slide: "Slide 4"
  text: "秒后立马松手，会听到咔哒锁门声，再重新拉门，看门能不能被拉开？"
  needs_source_confirmation: true
- node_id: n007
  type: ask
  source_slide: "Slide 4"
  text: "请问现在机器开始进水了吗？"
  needs_source_confirmation: true
- node_id: n008
  type: ask
  source_slide: "Slide 4"
  text: "请问刚才您有没有听见“滴滴”声或者“嗒”声？"
  needs_source_confirmation: true
- node_id: n009
  type: branch
  source_slide: "Slide 4"
  text: "门不能被拉开"
  needs_source_confirmation: true
- node_id: n010
  type: branch
  source_slide: "Slide 4"
  text: "不进水"
  needs_source_confirmation: true
- node_id: n011
  type: action
  source_slide: "Slide 4"
  text: "由于机器不支持多点触控，请您单指操作，按住“开始”键"
  needs_source_confirmation: true
- node_id: n012
  type: branch
  source_slide: "Slide 4"
  text: "秒，在听到嗒一声后松手（如图示"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 洗衣机/洗干一体机 问题"] --> B["路由命中：显示异常"]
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
  target_skill: washer-dryer-display-error
  device_type: 洗衣机/洗干一体机
  issue_type: 显示异常
  dc_code: null
  action_type: dispatch
  video_required: false
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

### Slide 1
- 洗衣机、洗干一体机故障树
- 不工作：不通电
- 异味
- 不工作：通电不工作（含不进水
- 热气、白烟、焦糊味
- 不工作：通电筒不转
- 其它问题
- 洗不干净
- 不工作：门关不上
- 其它问题
- 不加热
- 不工作：中途停机
- 其它问题
- 进水少
- 声音问题：声音大、异响
- 其它问题
- 衣物变形
- 声音问题：震动
- 大
- 其它问题
- 衣物洗坏
- 不脱水、不排水
- 其它问题
- 衣物变色

### Slide 4
- 返回目录
- 请您将机器门稍微往上提一提，再往里推一下，选择棉织物（或任意程序）看一下开始图标是否闪烁
- 请您看下显示屏上有没有一把钥匙图标亮起，或者
- E
- 代码显示
- 开始键不闪烁
- 开始键闪烁
- 您按住“开始”键
- 1
- 秒后立马松手，会听到咔哒锁门声，再重新拉门，看门能不能被拉开？
- 请问现在机器开始进水了吗？
- 请问刚才您有没有听见“滴滴”声或者“嗒”声？
- 门不能被拉开
- 门能被拉开
- 进水
- 不进水
- 由于机器不支持多点触控，请您单指操作，按住“开始”键
- 1
- 秒，在听到嗒一声后松手（如图示
- 我为您安排工程师上门检查
- 滴滴声
- 1
- 、咔哒咔哒两声
- 2

### Slide 7
- 返回目录
- 请问显示什么代码或有什么灯闪烁？
- 跳转“
- 显示异常
- ”
- 显示错误代码
- 灯闪烁
- 显示屏
- 指示灯不亮
- 请问是刚开始工作就停止了还是工作一段时间停止的？
- 无异常显示
- 我为您安排工程师上门检查
- 需要配件解决
- 建议您将机器关机，重新启动再试一下
- 刚开始工作
- A18000000000-Water not running in
- 不进水
