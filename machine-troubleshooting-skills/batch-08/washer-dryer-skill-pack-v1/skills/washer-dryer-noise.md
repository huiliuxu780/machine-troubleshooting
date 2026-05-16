---
name: washer-dryer-noise
description: Use when diagnosing or routing 洗衣机/洗干一体机 - 声音问题 from the enterprise troubleshooting source flow.
entry_keywords: ["洗衣机/洗干一体机", "声音问题", "声音", "噪音", "异响", "振动"]
---

# 洗衣机/洗干一体机 - 声音问题

## Source Scope

```yaml
source_batch: batch-08
source_file: zip-new-folder/新建文件夹/壁挂式洗衣机故障树_V1.0.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_壁挂式洗衣机故障树_V1.0.md
source_slides: ["Slide 1", "Slide 8", "Slide 12", "Slide 7"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `洗衣机/洗干一体机` with symptoms matching `声音问题` or these source keywords: 声音, 噪音, 异响, 振动.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["130000000000", "140000000000", "17E000000000", "17E000000Y31", "A18000000000"]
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
  source_slide: "Slide 8"
  text: "请问是新机第一次使用还是用了一段时间？"
  needs_source_confirmation: true
- node_id: n004
  type: ask
  source_slide: "Slide 8"
  text: "您可以在停机状态下，检查内筒是否有异物，同时用手转动内筒，听一听是否有异响？"
  needs_source_confirmation: true
- node_id: n005
  type: branch
  source_slide: "Slide 8"
  text: "已使用一段时间"
  needs_source_confirmation: true
- node_id: n006
  type: ask
  source_slide: "Slide 8"
  text: "、洗衣机在高速脱水的时候是否有很明显的晃动；"
  needs_source_confirmation: true
- node_id: n007
  type: ask
  source_slide: "Slide 8"
  text: "、检查一下进水管是否紧贴柜板或者墙壁（进水管由于水锤作用会抖动，可能发出敲打墙壁或柜子的声音"
  needs_source_confirmation: true
- node_id: n008
  type: branch
  source_slide: "Slide 8"
  text: "ACC"
  needs_source_confirmation: true
- node_id: n009
  type: action
  source_slide: "Slide 8"
  text: "派工"
  needs_source_confirmation: true
- node_id: n010
  type: branch
  source_slide: "Slide 8"
  text: "晃动严重"
  needs_source_confirmation: true
- node_id: n011
  type: action
  source_slide: "Slide 8"
  text: "建议您可以使用泡沫胶带或者海绵将柜板（墙面）与进水管隔开，以减轻或消除这种声音"
  needs_source_confirmation: true
- node_id: n012
  type: ask
  source_slide: "Slide 12"
  text: "请问有什么代码显示或有什么灯在闪烁？"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 洗衣机/洗干一体机 问题"] --> B["路由命中：声音问题"]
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
  target_skill: washer-dryer-noise
  device_type: 洗衣机/洗干一体机
  issue_type: 声音问题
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

### Slide 8
- 请问是新机第一次使用还是用了一段时间？
- 您可以在停机状态下，检查内筒是否有异物，同时用手转动内筒，听一听是否有异响？
- 已使用一段时间
- 刚开始使用
- 空筒无异响
- 空筒有异响
- 140000000000-Noise
- 噪音
- 140000000000-Noise
- 噪音
- 返回目录
- 140000000000-Noise
- 噪音
- 这可能是衣物拉链
- 纽扣洗涤时撞击内筒导致
- 声音大
- 异响
- 新机一般都不会有什么问题，您可以检查一下
- 1
- 、洗衣机在高速脱水的时候是否有很明显的晃动；
- 2
- 、检查一下进水管是否紧贴柜板或者墙壁（进水管由于水锤作用会抖动，可能发出敲打墙壁或柜子的声音
- ACC
- 派工

### Slide 12
- 返回目录
- 请问有什么代码显示或有什么灯在闪烁？
- 这是儿童锁功能被开启了，请您提供机器型号，我指导您取消就可以了
- 黑屏
- 跳转到“显示
- E
- 开头的故障代码”
- E
- 代码
- 转至不工作
- -
- 不通电
- 钥匙符号
- 我为您安排工程师上门检查
- 需要配件解决
- 1
- 、故障代码显示一半
