---
name: washer-dryer-noise
description: Use when diagnosing or routing 洗衣机/洗干一体机 - 声音问题 from the enterprise troubleshooting source flow.
entry_keywords: ["洗衣机/洗干一体机", "声音问题", "声音", "噪音", "异响", "振动"]
---

# 洗衣机/洗干一体机 - 声音问题

## Source Scope

```yaml
source_batch: batch-06
source_file: zip-new-folder/新建文件夹/5.洗衣机、洗干一体机故障树_V1.01.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_5.洗衣机_洗干一体机故障树_V1.01.md
source_slides: ["Slide 1", "Slide 7", "Slide 9", "Slide 11"]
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
dc_codes: ["130000000000", "140000000000", "17E000000000", "17E000000Y31", "A1B000000000", "A23200000000"]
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
  type: ask
  source_slide: "Slide 7"
  text: "请问是新机第一次使用还是用了一段时间？"
  needs_source_confirmation: true
- node_id: n004
  type: ask
  source_slide: "Slide 7"
  text: "您可以在停机状态下，检查内筒是否有异物，同时用手转动内筒，听一听是否有异响？"
  needs_source_confirmation: true
- node_id: n005
  type: action
  source_slide: "Slide 7"
  text: "我为您安排工程师上门检查"
  needs_source_confirmation: true
- node_id: n006
  type: branch
  source_slide: "Slide 7"
  text: "门推到位"
  needs_source_confirmation: true
- node_id: n007
  type: action
  source_slide: "Slide 7"
  text: "我们的洗衣机采用排水泵向外抽水，工作时会有呼哧声；脱水时转速较高，电机也会发出啸叫声，所以感觉声音大一些。建议您观察使用"
  needs_source_confirmation: true
- node_id: n008
  type: branch
  source_slide: "Slide 7"
  text: "空筒有异响"
  needs_source_confirmation: true
- node_id: n009
  type: action
  source_slide: "Slide 7"
  text: "提示：所有用户不愿意清理排水泵，希望直接上门的情形，均请提醒：清理排水泵比较简单，如果安排上门，不仅需要您等在家里，还会涉及费用，所以建议您先清理试试"
  needs_source_confirmation: true
- node_id: n010
  type: action
  source_slide: "Slide 7"
  text: "因为排水泵密封性比较强，可能比较难拧开，请您逆时针稍微用些力再试一下，或者请家人帮忙试一下"
  needs_source_confirmation: true
- node_id: n011
  type: action
  source_slide: "Slide 7"
  text: "清理排水泵比较简单，如果安排上门，不仅需要您等在家里，还会涉及费用，所以建议您先清理试试"
  needs_source_confirmation: true
- node_id: n012
  type: ask
  source_slide: "Slide 7"
  text: "确认排水泵有无异物"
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

### Slide 7
- 声音大
- 异响
- 请问是新机第一次使用还是用了一段时间？
- 您可以在停机状态下，检查内筒是否有异物，同时用手转动内筒，听一听是否有异响？
- 这可能是硬币等杂物掉进排水泵导致。我们在网上有一个指导清理的视频，操作很简单。您关注一下西门子家电微信公众号，输入“排水泵”就可以查看了
- 我为您安排工程师上门检查
- 已使用一段时间
- 门推到位
- 我们的洗衣机采用排水泵向外抽水，工作时会有呼哧声；脱水时转速较高，电机也会发出啸叫声，所以感觉声音大一些。建议您观察使用
- 140000000000-Noise
- 噪音
- 刚开始使用
- 空筒无异响
- 空筒有异响
- 提示：所有用户不愿意清理排水泵，希望直接上门的情形，均请提醒：清理排水泵比较简单，如果安排上门，不仅需要您等在家里，还会涉及费用，所以建议您先清理试试
- 如果用户不接受查看公众号，请在线指导用户
- 洗衣机排水泵清洁方法和清洁频率（含视频
- 我为您安排工程师上门检查
- 因为排水泵密封性比较强，可能比较难拧开，请您逆时针稍微用些力再试一下，或者请家人帮忙试一下
- 清理排水泵比较简单，如果安排上门，不仅需要您等在家里，还会涉及费用，所以建议您先清理试试
- 清理过排水泵，问题未解决
- 排水泵拧不开
- 用户表示清理排水泵有些麻烦
- 电话解决

### Slide 9
- 不脱水与不排水
- 请问现在内筒中有水吗？
- 我为您安排工程师上门检查
- 需要配件解决
- 跳转至“
- 不脱水与不排水：筒内有水”
- 每一次都不脱水
- 内筒有水
- 1
- 、内筒没水
- 2
- 、单脱水程序不脱水
- 为什么单件衣物
- 床单会脱不干？
- 单件衣物（如浴袍、浴巾等）或大件衣物（如床单、被罩或者窗帘等）在脱水的时（由于离心力的作用）容易聚集在滚筒一侧或缠绕在一起，造成的偏心会触发机器的平衡系统，自动降低脱水转速，这个设计是为了保护机器和衣物：如果桶内发生了偏心，但还在高速的转动，机器不但运行声音比较大，可能还会受到损伤；衣物也容易发生褶皱、变形。建议您稍后抖散衣物重新摆放，再选择单脱水试一下
- 建议
- 单件衣物
