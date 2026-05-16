---
name: dishwasher-heating-abnormal
description: Use when diagnosing or routing 洗碗机 - 加热异常 from the enterprise troubleshooting source flow.
entry_keywords: ["洗碗机", "加热异常", "加热异常", "不加热", "加热慢", "加热过度", "加热不均"]
---

# 洗碗机 - 加热异常

## Source Scope

```yaml
source_batch: batch-03
source_file: zip-1/1/GGN_洗碗机产品故障树_V1.0.pptx
extracted_text: source-ppts/extracted-text/zip-1_1_GGN_洗碗机产品故障树_V1.0.md
source_slides: ["Slide 2", "Slide 7", "Slide 15"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `洗碗机` with symptoms matching `加热异常` or these source keywords: 加热异常, 不加热, 加热慢, 加热过度, 加热不均.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["A11000000000", "A110S1000000", "A110S2000000", "A23100000000", "A233C4000000"]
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
- path: "source-ppts/raw/zip-1/1/洗碗机故障代码(Exx).pdf"
  file_type: "pdf"
  parse_status: "parsed_basic_pdf_text"
  extracted_text: "source-ppts/extracted-references/zip-1_1_洗碗机故障代码_Exx_.md"
- path: "source-ppts/raw/zip-1/1/洗碗机故障代码(Exxx).pdf"
  file_type: "pdf"
  parse_status: "parsed_basic_pdf_text"
  extracted_text: "source-ppts/extracted-references/zip-1_1_洗碗机故障代码_Exxx_.md"
```

Reference files are linked for traceability. XLSX files and many PDFs have extracted Markdown under `source-ppts/extracted-references/`; PNG files may be metadata-only. Code meanings still require business validation before production use.

## Source-Derived Decision Nodes

```yaml
decision_nodes:
- node_id: n001
  type: ask
  source_slide: "Slide 7"
  text: "请检查光亮剂是否足够"
  needs_source_confirmation: true
- node_id: n002
  type: ask
  source_slide: "Slide 7"
  text: "或光亮剂是否消耗完毕"
  needs_source_confirmation: true
- node_id: n003
  type: ask
  source_slide: "Slide 7"
  text: "请问是餐具有水还是内腔侧壁或者碗篮上有水？"
  needs_source_confirmation: true
- node_id: n004
  type: branch
  source_slide: "Slide 7"
  text: "碗篮有水"
  needs_source_confirmation: true
- node_id: n005
  type: ask
  source_slide: "Slide 7"
  text: "请问餐具是洗完当天就取出的还是第二天拿出来的？"
  needs_source_confirmation: true
- node_id: n006
  type: branch
  source_slide: "Slide 7"
  text: "侧壁有水"
  needs_source_confirmation: true
- node_id: n007
  type: ask
  source_slide: "Slide 7"
  text: "请问洗涤程序结束后打开门，碗碟是热的吗？"
  needs_source_confirmation: true
- node_id: n008
  type: ask
  source_slide: "Slide 7"
  text: "请问显示什么样的图标或代码？"
  needs_source_confirmation: true
- node_id: n009
  type: action
  source_slide: "Slide 7"
  text: "派工"
  needs_source_confirmation: true
- node_id: n010
  type: action
  source_slide: "Slide 7"
  text: "跳转到“显示"
  needs_source_confirmation: true
- node_id: n011
  type: ask
  source_slide: "Slide 7"
  text: "提醒：也可以通过型号在对比工具查询机器是否带有相关附加功能"
  needs_source_confirmation: true
- node_id: n012
  type: action
  source_slide: "Slide 7"
  text: "请适当增加光亮剂投放量，观察使用"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 洗碗机 问题"] --> B["路由命中：加热异常"]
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
  target_skill: dishwasher-heating-abnormal
  device_type: 洗碗机
  issue_type: 加热异常
  dc_code: null
  action_type: dispatch
  video_required: false
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

### Slide 2
- 洗碗机故障树
- Page 2
- 异常显示或图标
- 漏水
- 不工作（通电不工作
- 不通电
- 不烘干、烘干效果差
- 洗不干净：洗涤用品
- 食物残渣、油渍残留
- 洗不干净：白色粉状
- 颗粒状水垢残留
- 洗不干净：水渍
- 彩色条纹
- 洗不干净：餐具发黑
- 褪色
- 染色
- 洗不干净：玻璃杯有雾状
- 洗不干净：内部有泡沫
- 不进水
- 不排水
- 机器内有水
- 不加热
- 水是凉的
- 洗涤用品摆放错误

### Slide 7
- 非故障的原因备注
- 冷凝烘干原理会导致内腔中出现水滴。空气中的水分凝结在内壁上，流失并被排出
- 使用多效合一的洗涤剂的干燥性能较差
- 未使用漂洗剂或漂洗剂的量设定过低
- 由于塑料不能很好地储存热量，所以也不会很好地干燥
- 选择的程序没有烘干阶段或者烘干阶段太短
- 针对新机，在添加光亮剂、洗碗粉情况下，使用
- 6-7
- 次，内壁烘干效果会有改善。原因：新机内壁有油膜
- 烘干问题
- ——
- 不烘干、烘干效果差
- Internal
- 请检查光亮剂是否足够
- 或光亮剂是否消耗完毕
- 请问是餐具有水还是内腔侧壁或者碗篮上有水？
- 碗篮有水
- 餐具有水
- 请问餐具是洗完当天就取出的还是第二天拿出来的？
- 侧壁有水
- 隔
- 天取出
- 当天取出
- 请问洗涤程序结束后打开门，碗碟是热的吗？

### Slide 15
- 不加热
- 水是凉的
- 洗碗机故障树
- Page 16
- Internal
- 在机器程序刚结束时，请您看一下
- 碗碟是不是热的
- ？或是选择一个高温的洗涤程序，例如强快洗，在洗涤中途摸一下门板或机器侧边，感受一下是否是热的？
- 洗涤刚结束时，如果碗碟是热的，说明机器正常，请您继续使用
- 如果故障依旧出现，您可以再联系我们，请您关注一下机器上是否有
- E
- 开头的代码或图标显示，可以让我们更好的帮您判断机器状态
- 请您查看显示屏上是否有
- E
- 开头的代码或水龙头灯之类的图标显示？
- 热
- 不热
