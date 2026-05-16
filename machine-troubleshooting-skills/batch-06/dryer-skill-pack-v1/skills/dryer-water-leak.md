---
name: dryer-water-leak
description: Use when diagnosing or routing 干衣机 - 漏水 from the enterprise troubleshooting source flow.
entry_keywords: ["干衣机", "漏水", "漏水", "积水", "冷凝水"]
---

# 干衣机 - 漏水

## Source Scope

```yaml
source_batch: batch-06
source_file: zip-new-folder/新建文件夹/6.干衣机故障树_V1.0.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_6.干衣机故障树_V1.0.md
source_slides: ["Slide 7", "Slide 8", "Slide 13", "Slide 2"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `干衣机` with symptoms matching `漏水` or these source keywords: 漏水, 积水, 冷凝水.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["111100000000", "11A200000000", "140000000000", "144000000000", "170000000000", "A50100000000", "A50100X30000"]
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
  source_slide: "Slide 7"
  text: "烘干过程中会有呼呼声、嗡嗡声，您听到的是什么声音？"
  needs_source_confirmation: true
- node_id: n002
  type: branch
  source_slide: "Slide 7"
  text: "呼呼声"
  needs_source_confirmation: true
- node_id: n003
  type: branch
  source_slide: "Slide 7"
  text: "噪音"
  needs_source_confirmation: true
- node_id: n004
  type: action
  source_slide: "Slide 7"
  text: "机器工作时需要通风，会发出呼呼声。请您不用担心"
  needs_source_confirmation: true
- node_id: n005
  type: action
  source_slide: "Slide 7"
  text: "冷凝水盒中的过滤器，自动清洁过程中会发出咔嗒声。请您不用担心"
  needs_source_confirmation: true
- node_id: n006
  type: action
  source_slide: "Slide 7"
  text: "冷凝水通过抽水泵抽入到冷凝水盒中，会发出排水声。请您不用担心"
  needs_source_confirmation: true
- node_id: n007
  type: action
  source_slide: "Slide 7"
  text: "我为您安排工程师上门检查机器"
  needs_source_confirmation: true
- node_id: n008
  type: branch
  source_slide: "Slide 7"
  text: "不通电"
  needs_source_confirmation: true
- node_id: n009
  type: action
  source_slide: "Slide 7"
  text: "通电桶不转"
  needs_source_confirmation: true
- node_id: n010
  type: branch
  source_slide: "Slide 7"
  text: "话术"
  needs_source_confirmation: true
- node_id: n011
  type: action
  source_slide: "Slide 7"
  text: "某些程序或者设置下，为了实现快速烘干（比如选择了提速附加功能），压缩机在程序的部分工作阶段会高速运转，此时可能会产生较大的声音"
  needs_source_confirmation: true
- node_id: n012
  type: branch
  source_slide: "Slide 7"
  text: "提醒"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 干衣机 问题"] --> B["路由命中：漏水"]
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
  target_skill: dryer-water-leak
  device_type: 干衣机
  issue_type: 漏水
  dc_code: null
  action_type: dispatch
  video_required: false
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

### Slide 7
- 烘干机故障树
- Page 6
- Internal
- 声音问题
- 烘干过程中会有呼呼声、嗡嗡声，您听到的是什么声音？
- 呼呼声
- 140000000000-Noise
- 噪音
- 机器工作时需要通风，会发出呼呼声。请您不用担心
- 这是机器正常工作的声音，比如风扇、压缩机都会发出类似的声音
- 冷凝水盒中的过滤器，自动清洁过程中会发出咔嗒声。请您不用担心
- 冷凝水通过抽水泵抽入到冷凝水盒中，会发出排水声。请您不用担心
- 我为您安排工程师上门检查机器
- 144000000000-Humming noise
- 嗡嗡声
- 嗡嗡声
- 咔嗒声
- 排水声
- 其他声音
- 不通电
- 通电桶不转
- 不烘干、烘干效果差
- 烘干时间异常、运行几分钟就结束
- 声音问题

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

### Slide 13
- 烘干机故障树
- Page 11
- Internal
- 漏水
- 请您看一下机器哪个部位漏水？
- 冷凝水盒处漏水
- A50100000000-Water leak
- 漏水
- 我为您安排技术员人员上门检查
- 烘干时会有冷凝水产生，这是正常的，建议您用干布擦拭即可
- 可能是冷凝水盒内的水满了，建议您将水清空并推到位
- 提醒：无论用户是否接受解释，如果漏水造成财产损失或用户要求赔偿，请生成紧急投诉
- 底部挡板处漏水
- 其它位置
- 不清楚漏水位置
- 不通电
- 通电桶不转
