---
name: washer-dryer-display-error
description: Use when diagnosing or routing 洗衣机/洗干一体机 - 显示异常 from the enterprise troubleshooting source flow.
entry_keywords: ["洗衣机/洗干一体机", "显示异常", "显示异常", "故障代码", "E代码", "E 代码", "异常显示", "显示"]
---

# 洗衣机/洗干一体机 - 显示异常

## Source Scope

```yaml
source_batch: batch-06
source_file: zip-new-folder/新建文件夹/5.洗衣机、洗干一体机故障树_V1.01.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_5.洗衣机_洗干一体机故障树_V1.01.md
source_slides: ["Slide 1", "Slide 3", "Slide 6", "Slide 11"]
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
dc_codes: ["130000000000", "17E000000000", "17E000000Y31", "6902Y5000000", "A18000000000", "A180X4000000", "A28700000000"]
action_markers:
  acc_or_phone_resolution: true
  dispatch_or_onsite: true
  transfer_or_specialist: false
  video_required_or_mentioned: true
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
  type: branch
  source_slide: "Slide 1"
  text: "烘干问题:不烘干/程序不运行"
  needs_source_confirmation: true
- node_id: n002
  type: action
  source_slide: "Slide 1"
  text: "不工作：通电筒不转"
  needs_source_confirmation: true
- node_id: n003
  type: branch
  source_slide: "Slide 3"
  text: "返回目录"
  needs_source_confirmation: true
- node_id: n004
  type: ask
  source_slide: "Slide 3"
  text: "请您将机器门稍微往上提一提，再往里推一下，选择棉织物（或任意程序）看一下开始图标是否闪烁"
  needs_source_confirmation: true
- node_id: n005
  type: ask
  source_slide: "Slide 3"
  text: "请您看下显示屏上有没有童锁图标亮起，或者"
  needs_source_confirmation: true
- node_id: n006
  type: branch
  source_slide: "Slide 3"
  text: "代码显示"
  needs_source_confirmation: true
- node_id: n007
  type: ask
  source_slide: "Slide 3"
  text: "秒后立马松手，会听到咔哒锁门声，再重新拉门，看门能不能被拉开？"
  needs_source_confirmation: true
- node_id: n008
  type: ask
  source_slide: "Slide 3"
  text: "请问现在机器开始进水了吗？"
  needs_source_confirmation: true
- node_id: n009
  type: ask
  source_slide: "Slide 3"
  text: "请问刚才您有没有听见“滴滴”声或者“嗒”声？"
  needs_source_confirmation: true
- node_id: n010
  type: branch
  source_slide: "Slide 3"
  text: "门不能被拉开"
  needs_source_confirmation: true
- node_id: n011
  type: branch
  source_slide: "Slide 3"
  text: "不进水"
  needs_source_confirmation: true
- node_id: n012
  type: action
  source_slide: "Slide 3"
  text: "由于机器不支持多点触控，请您单指操作，按住“开始”键"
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
  video_required: true
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

### Slide 1
- 洗衣机、洗干一体机故障树
- 不工作：不通电
- 漏水、不密封
- 不工作：通电不工作（含不进水
- 烘干问题:不烘干/程序不运行
- 不工作：通电筒不转
- 烘干问题:烘干效果差
- 不工作：门关不上
- 其它问题:洗不干净
- 不工作：中途停机（含烘干
- 其它问题:不加热
- 声音问题：声音大、异响
- 其它问题:进水少、进水慢
- 声音问题：震动、跳动
- 同时有：声音大
- 其它问题:衣物洗坏、变色、变形
- 不脱水、不排水
- 同时有：门打不开、异响、声音大
- 其它问题:边进水边排水/一直进水（进水不停
- 显示异常/报警：钥匙符号、故障代码、故障信号、黑屏
- 同时有：门打不开
- 其它问题:iDos不能自动投放
- 门打不开
- 其它问题:洗涤剂有残留

### Slide 3
- 不工作：通电不工作（含不进水
- 返回目录
- 请您将机器门稍微往上提一提，再往里推一下，选择棉织物（或任意程序）看一下开始图标是否闪烁
- 请您看下显示屏上有没有童锁图标亮起，或者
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

### Slide 6
- 不工作
- -
- 中途停机
- 提醒
- 同时含门打不开情况，可确认是否有紧急开门，可先指导排水泵排水，再使用紧急开门
- WIKI
- 链接
- 部分洗衣机具有的紧急开门装置是什么，怎么使用？
- 提醒
- 如果用户提及以下两种程序，请解释
- 羊毛洗程序
- 是根据羊毛织物的特性，为保护织物而设计的羊毛织物专用且以浸泡为主的洗涤方式，所以滚筒的运转频率很低
- 浸泡洗程序
- 主要以浸泡为主，滚筒转动频率低，不会进行洗涤，且无排水和脱水功能
- 返回目录
- 请问显示什么代码或有什么灯闪烁？
- 跳转“
