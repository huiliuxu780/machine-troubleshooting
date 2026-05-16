---
name: dishwasher-display-error
description: Use when diagnosing or routing 洗碗机 - 显示异常 from the enterprise troubleshooting source flow.
entry_keywords: ["洗碗机", "显示异常", "显示异常", "故障代码", "E代码", "E 代码", "异常显示", "显示"]
---

# 洗碗机 - 显示异常

## Source Scope

```yaml
source_batch: batch-03
source_file: zip-1/1/GGN_洗碗机产品故障树_V1.0.pptx
extracted_text: source-ppts/extracted-text/zip-1_1_GGN_洗碗机产品故障树_V1.0.md
source_slides: ["Slide 5", "Slide 2", "Slide 4", "Slide 7"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `洗碗机` with symptoms matching `显示异常` or these source keywords: 显示异常, 故障代码, E代码, E 代码, 异常显示, 显示.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["11A200000000", "130000000000", "130700000000", "160100XH1000", "17E000000000", "17E00000000H", "17E000000999", "17E000000AI1", "17E000000Y07", "17E000000Y26", "17E000000Y27", "17E000000Y28", "17E000000Y75", "17E000000Y83", "17E000000Z32", "6902R3000000", "6902Y5000000", "693000000000", "69C100000000", "A11000000000", "A23100000000", "A233C4000000"]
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
  type: branch
  source_slide: "Slide 5"
  text: "然后再重新运行程序尝试。如果故障依旧"
  needs_source_confirmation: true
- node_id: n002
  type: action
  source_slide: "Slide 5"
  text: "出现，您可以再联系我们"
  needs_source_confirmation: true
- node_id: n003
  type: action
  source_slide: "Slide 5"
  text: "我们安排"
  needs_source_confirmation: true
- node_id: n004
  type: ask
  source_slide: "Slide 5"
  text: "请问显示什么样的图标或代码？"
  needs_source_confirmation: true
- node_id: n005
  type: branch
  source_slide: "Slide 5"
  text: "这是洗碗盐指示，表示需要添加洗碗盐了"
  needs_source_confirmation: true
- node_id: n006
  type: ask
  source_slide: "Slide 5"
  text: "请问您的洗碗机"
  needs_source_confirmation: true
- node_id: n007
  type: ask
  source_slide: "Slide 5"
  text: "是显示屏显示还是只有灯进行显示的机器呢？"
  needs_source_confirmation: true
- node_id: n008
  type: branch
  source_slide: "Slide 5"
  text: "洗碗盐指示灯"
  needs_source_confirmation: true
- node_id: n009
  type: ask
  source_slide: "Slide 5"
  text: "除了水龙头图标外，是否还有其它故障代码显示？如字母"
  needs_source_confirmation: true
- node_id: n010
  type: branch
  source_slide: "Slide 5"
  text: "多少"
  needs_source_confirmation: true
- node_id: n011
  type: branch
  source_slide: "Slide 5"
  text: "无故障代码"
  needs_source_confirmation: true
- node_id: n012
  type: ask
  source_slide: "Slide 5"
  text: "请您看一下水龙头是不是没有打开？（水龙头顺时针旋转是关闭，逆时针旋转是打开"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 洗碗机 问题"] --> B["路由命中：显示异常"]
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
  target_skill: dishwasher-display-error
  device_type: 洗碗机
  issue_type: 显示异常
  dc_code: null
  action_type: dispatch
  video_required: false
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

### Slide 5
- 可能是内腔底部的滤网堵塞导致
- 机器
- 应该
- 没有问题
- 您可以
- 先清理滤网，长按开始键
- 4
- 秒进行机器复位
- 然后再重新运行程序尝试。如果故障依旧
- 出现，您可以再联系我们
- 我们安排
- 工程师
- 上门帮您检查
- 异常显示或图标
- 洗碗机故障树
- Page 3
- 请问显示什么样的图标或代码？
- 这是洗碗盐指示，表示需要添加洗碗盐了
- 请问您的洗碗机
- 是显示屏显示还是只有灯进行显示的机器呢？
- 洗碗盐指示灯
- 漂洗剂
- 光亮剂指示灯
- 水龙头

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

### Slide 4
- 通电
- 不工作
- 洗碗机故障树
- Page 6
- 请您关闭机器门，然后尝试是否可以切换选择机器一个其他的程序
- 这说明机器已经开始运行了。前期可能是机器门未关好导致的。您后期可以继续使用，如果故障依旧出现，您可以再联系我们
- 请您切换一个洗涤程序，按一下开始键，然后关上机器门
- 稍微用力往里推一下
- 观察门底下的地面上是否有投射光点或者图案？
- 备注：听一下是否有嘎达的声音，并且机器内部有开始运行的声音了
- 是
- 否
- 全嵌
- 光点长亮
- 是
- 否
- 派工
