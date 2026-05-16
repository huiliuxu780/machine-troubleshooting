---
name: dishwasher-button-problem
description: Use when diagnosing or routing 洗碗机 - 按键问题 from the enterprise troubleshooting source flow.
entry_keywords: ["洗碗机", "按键问题", "按键", "触摸", "面板"]
---

# 洗碗机 - 按键问题

## Source Scope

```yaml
source_batch: batch-05
source_file: zip-new-folder/新建文件夹/11-洗碗机故障树_V1.0.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_11-洗碗机故障树_V1.0.md
source_slides: ["Slide 2", "Slide 7", "Slide 17", "Slide 19"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `洗碗机` with symptoms matching `按键问题` or these source keywords: 按键, 触摸, 面板.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["130000000000", "15002W00000", "15002X000000", "1500H8000000", "1500R4000000", "160100112000", "16B400XQ3000", "17E000000Y42", "690100000000", "690200000000", "6902I7000000", "6902R3000000", "6902Y4000000", "6902Y5000000", "693000000000", "694200000000", "698A00000000", "69C100000000", "A11000000000", "A23100000000", "A233C4000000"]
action_markers:
  acc_or_phone_resolution: true
  dispatch_or_onsite: true
  transfer_or_specialist: false
  video_required_or_mentioned: false
  user_acceptance_branch: false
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
  source_slide: "Slide 7"
  text: "Internal"
  needs_source_confirmation: true
- node_id: n002
  type: action
  source_slide: "Slide 7"
  text: "漂洗剂有助于机器的烘干，需要添加漂洗剂到机器里面，同时建议您将漂洗剂设置调高至"
  needs_source_confirmation: true
- node_id: n003
  type: action
  source_slide: "Slide 7"
  text: "用户表示使用了多效合一洗涤块，请解释“三合一的清洁产品其烘干效果相对较差，建议您使用单独的漂洗剂"
  needs_source_confirmation: true
- node_id: n004
  type: ask
  source_slide: "Slide 7"
  text: "请问机器面板上是否带有晶蕾储存"
  needs_source_confirmation: true
- node_id: n005
  type: branch
  source_slide: "Slide 7"
  text: "清新储存"
  needs_source_confirmation: true
- node_id: n006
  type: ask
  source_slide: "Slide 7"
  text: "储存按键？"
  needs_source_confirmation: true
- node_id: n007
  type: branch
  source_slide: "Slide 7"
  text: "无晶蕾储存或"
  needs_source_confirmation: true
- node_id: n008
  type: action
  source_slide: "Slide 7"
  text: "如用户表示使用了多效合一洗涤块，请解释“三合一的清洁产品其烘干效果相对较差，建议您使用单独的漂洗剂”"
  needs_source_confirmation: true
- node_id: n009
  type: ask
  source_slide: "Slide 7"
  text: "请问是餐具有水还是内腔侧壁或者碗篮上有水？"
  needs_source_confirmation: true
- node_id: n010
  type: branch
  source_slide: "Slide 7"
  text: "内腔"
  needs_source_confirmation: true
- node_id: n011
  type: ask
  source_slide: "Slide 7"
  text: "请问餐具是洗完当天就取出的还是第二天拿出来的？"
  needs_source_confirmation: true
- node_id: n012
  type: branch
  source_slide: "Slide 7"
  text: "都有水"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 洗碗机 问题"] --> B["路由命中：按键问题"]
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
  target_skill: dishwasher-button-problem
  device_type: 洗碗机
  issue_type: 按键问题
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
- 异常
- 显示或图标
- 漏水
- 不
- 工作（通电不工作
- 不
- 通电
- 不
- 烘干、烘干效果
- 差
- 洗
- 不干净：洗涤用品
- 食物残渣、油渍残留
- 洗
- 不干净：白色粉状
- 颗粒状水垢残留
- 洗
- 不干净：水渍
- 彩色条纹
- 洗
- 不干净：餐具发黑
- 褪色

### Slide 7
- 非故障的原因备注
- 冷凝烘干原理
- 会
- 导致内腔中出现水滴。空气
- 中的水分凝结在内壁上，流失并
- 被排出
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
- 漂洗剂有助于机器的烘干，需要添加漂洗剂到机器里面，同时建议您将漂洗剂设置调高至
- R05
- 推荐您在下次洗涤时选择“节能洗
- 超净洗
- +
- 加强烘干”的组合程序，等程序结束
- 20

### Slide 17
- 门出现故障（门关不上
- 门打不开
- 封条掉落
- 无法自动开门
- 洗碗机故障树
- Page 19
- Internal
- 请问您家洗碗机门出现了什么问题？
- 洗碗机门是可以正常关闭的，程序也是可以正常启动的，您可以继续使用尝试
- 如果故障依旧出现，您可以再联系
- 我们
- 请
- 您稍微更用力关闭机器门后，检查机器程序是否能够正常启动？
- 您看
- 一下洗碗机顶部有没有凸出的塑料片（儿童锁
- 请问显示屏有没有显示
- CL
