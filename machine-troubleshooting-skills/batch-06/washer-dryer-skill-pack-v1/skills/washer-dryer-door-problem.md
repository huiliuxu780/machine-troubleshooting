---
name: washer-dryer-door-problem
description: Use when diagnosing or routing 洗衣机/洗干一体机 - 门问题 from the enterprise troubleshooting source flow.
entry_keywords: ["洗衣机/洗干一体机", "门问题", "门打不开", "门关不上", "门关不严", "门体", "门"]
---

# 洗衣机/洗干一体机 - 门问题

## Source Scope

```yaml
source_batch: batch-06
source_file: zip-new-folder/新建文件夹/5.洗衣机、洗干一体机故障树_V1.01.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_5.洗衣机_洗干一体机故障树_V1.01.md
source_slides: ["Slide 1", "Slide 5", "Slide 6", "Slide 13"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `洗衣机/洗干一体机` with symptoms matching `门问题` or these source keywords: 门打不开, 门关不上, 门关不严, 门体, 门.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["160100X16000", "160100X36000", "17E000000Y31", "6902Y4000000", "A18000000000", "A28700000000"]
action_markers:
  acc_or_phone_resolution: true
  dispatch_or_onsite: true
  transfer_or_specialist: false
  video_required_or_mentioned: true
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
  text: "烘干问题:不烘干/程序不运行"
  needs_source_confirmation: true
- node_id: n002
  type: action
  source_slide: "Slide 1"
  text: "不工作：通电筒不转"
  needs_source_confirmation: true
- node_id: n003
  type: action
  source_slide: "Slide 5"
  text: "我为您安排工程师上门检查"
  needs_source_confirmation: true
- node_id: n004
  type: branch
  source_slide: "Slide 5"
  text: "门推到位，但不工作"
  needs_source_confirmation: true
- node_id: n005
  type: action
  source_slide: "Slide 5"
  text: "跳转：不工作：通电不工作（含不进水"
  needs_source_confirmation: true
- node_id: n006
  type: ask
  source_slide: "Slide 6"
  text: "同时含门打不开情况，可确认是否有紧急开门，可先指导排水泵排水，再使用紧急开门"
  needs_source_confirmation: true
- node_id: n007
  type: branch
  source_slide: "Slide 6"
  text: "WIKI"
  needs_source_confirmation: true
- node_id: n008
  type: ask
  source_slide: "Slide 6"
  text: "部分洗衣机具有的紧急开门装置是什么，怎么使用？"
  needs_source_confirmation: true
- node_id: n009
  type: branch
  source_slide: "Slide 6"
  text: "如果用户提及以下两种程序，请解释"
  needs_source_confirmation: true
- node_id: n010
  type: branch
  source_slide: "Slide 6"
  text: "羊毛洗程序"
  needs_source_confirmation: true
- node_id: n011
  type: action
  source_slide: "Slide 6"
  text: "是根据羊毛织物的特性，为保护织物而设计的羊毛织物专用且以浸泡为主的洗涤方式，所以滚筒的运转频率很低"
  needs_source_confirmation: true
- node_id: n012
  type: branch
  source_slide: "Slide 6"
  text: "浸泡洗程序"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 洗衣机/洗干一体机 问题"] --> B["路由命中：门问题"]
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
  target_skill: washer-dryer-door-problem
  device_type: 洗衣机/洗干一体机
  issue_type: 门问题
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

### Slide 5
- 不工作
- -
- 门关不上
- 如果门没有推到位会关不好。您可以将机器门稍微往上提一提，再往里推一下，听到咔一声就表示关好了
- 我为您安排工程师上门检查
- 需要配件解决
- 门推不倒位
- 门关不好
- 我为您安排工程师上门检查
- 需要配件解决
- 160100X16000/Mechanical damage/ Window / Door
- 门或者门窗损坏
- 用户不接受门提一提才能关好
- 160100X16000/Mechanical damage/ Window / Door
- 门或者门窗损坏
- 返回目录
- 门推到位，但不工作
- 跳转：不工作：通电不工作（含不进水
- 160100X16000/Mechanical damage/ Window / Door
- 门或者门窗损坏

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
- 显示异常
- ”
- 显示错误代码
- 灯闪烁
