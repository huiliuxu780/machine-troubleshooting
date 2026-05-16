---
name: microwave-oven-noise
description: Use when diagnosing or routing 微波炉 - 声音问题 from the enterprise troubleshooting source flow.
entry_keywords: ["微波炉", "声音问题", "声音", "噪音", "异响", "振动"]
---

# 微波炉 - 声音问题

## Source Scope

```yaml
source_batch: batch-05
source_file: zip-new-folder/新建文件夹/15-微波炉故障树_V1.0.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_15-微波炉故障树_V1.0.md
source_slides: ["Slide 10", "Slide 1", "Slide 2", "Slide 3"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `微波炉` with symptoms matching `声音问题` or these source keywords: 声音, 噪音, 异响, 振动.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["111100000000", "11A200000000", "1400H1000000"]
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
- path: "source-ppts/raw/zip-1/1/BM220xxx故障代码xxx.pdf"
  file_type: "pdf"
  parse_status: "parsed_basic_pdf_text"
  extracted_text: "source-ppts/extracted-references/zip-1_1_BM220xxx故障代码xxx.md"
- path: "source-ppts/raw/zip-1/1/BM450xxx故障代码.pdf"
  file_type: "pdf"
  parse_status: "parsed_basic_pdf_text"
  extracted_text: "source-ppts/extracted-references/zip-1_1_BM450xxx故障代码.md"
- path: "source-ppts/raw/zip-1/1/BMP22xxx故障代码.pdf"
  file_type: "pdf"
  parse_status: "parsed_basic_pdf_text"
  extracted_text: "source-ppts/extracted-references/zip-1_1_BMP22xxx故障代码.md"
- path: "source-ppts/raw/zip-1/1/BMP25xxx故障代码.pdf"
  file_type: "pdf"
  parse_status: "parsed_basic_pdf_text"
  extracted_text: "source-ppts/extracted-references/zip-1_1_BMP25xxx故障代码.md"
```

Reference files are linked for traceability. XLSX files and many PDFs have extracted Markdown under `source-ppts/extracted-references/`; PNG files may be metadata-only. Code meanings still require business validation before production use.

## Source-Derived Decision Nodes

```yaml
decision_nodes:
- node_id: n001
  type: ask
  source_slide: "Slide 10"
  text: "请问机器工作的时候有嗡嗡声、噼啪声还是有其他的声音？"
  needs_source_confirmation: true
- node_id: n002
  type: action
  source_slide: "Slide 10"
  text: "我为您安排技术人员上门检查"
  needs_source_confirmation: true
- node_id: n003
  type: ask
  source_slide: "Slide 10"
  text: "您是否使用了金属餐具进行加热？"
  needs_source_confirmation: true
- node_id: n004
  type: action
  source_slide: "Slide 10"
  text: "建议您观察使用，有需要请再联系我们"
  needs_source_confirmation: true
- node_id: n005
  type: action
  source_slide: "Slide 10"
  text: "金边餐具在机器中容易引起打火，请您使用玻璃或者陶瓷"
  needs_source_confirmation: true
- node_id: n006
  type: branch
  source_slide: "Slide 10"
  text: "等微波炉专用餐具"
  needs_source_confirmation: true
- node_id: n007
  type: action
  source_slide: "Slide 10"
  text: "金属餐具在机器中容易引起打火，请您使用玻璃或者陶瓷"
  needs_source_confirmation: true
- node_id: n008
  type: branch
  source_slide: "Slide 10"
  text: "声音问题"
  needs_source_confirmation: true
- node_id: n009
  type: action
  source_slide: "Slide 10"
  text: "圆盘不转动"
  needs_source_confirmation: true
- node_id: n010
  type: ask
  source_slide: "Slide 2"
  text: "不方便确认插座是否有电"
  needs_source_confirmation: true
- node_id: n011
  type: action
  source_slide: "Slide 2"
  text: "请您联系物业或电工进行电路检查"
  needs_source_confirmation: true
- node_id: n012
  type: ask
  source_slide: "Slide 2"
  text: "您可以用别的小电器插在微波炉的插座上，看是否有电"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 微波炉 问题"] --> B["路由命中：声音问题"]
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
  target_skill: microwave-oven-noise
  device_type: 微波炉
  issue_type: 声音问题
  dc_code: null
  action_type: dispatch
  video_required: false
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

### Slide 10
- 带金属边的餐具
- 无高油脂食物
- 不接受更换餐具
- 尝试更换餐具
- 有高油脂食物
- 接受解释
- 摆放了合适的餐具
- 摆放了金属餐具
- 不接受风扇声音
- 接受风扇声音解释
- 噼啪声
- 打火声
- 嗡嗡声
- 微波炉故障
- 其他声音
- 请问机器工作的时候有嗡嗡声、噼啪声还是有其他的声音？
- 我为您安排技术人员上门检查
- 这是风机工作的声音，机器在工作的时候，风机会同时散热
- 您是否使用了金属餐具进行加热？
- 我为您安排技术人员上门检查
- 建议您观察使用，有需要请再联系我们
- 可能是加热的食物中含有高油脂，比如肥肉。加热时，油分子爆裂，会产生这样的声音
- 建议您观察使用，有需要请再联系我们
- 建议您观察使用，有需要请再联系我们

### Slide 1
- 微波炉故障树
- 加热异常
- 不加热
- 加热慢
- 加热过度
- 加热不均匀
- 声音问题
- 圆盘不转动
- 不工作
- 不通电
- 不显示
- 烧烤功能异常
- 食物没烤熟
- 食物焦糊
- 门打不开
- 照明灯不亮
- 显示异常

### Slide 2
- 1.
- 电源插座有电
- 2.
- 不方便确认插座是否有电
- 我为您安排技术人员上门检查
- 请您联系物业或电工进行电路检查
- 电源插座没有电
- 您可以用别的小电器插在微波炉的插座上，看是否有电
- 不
- 工作
- 加热异常
- 声音问题
- 圆盘转不动
- 烧烤功能异常
- 门打不开
- 照明灯不亮
- 显示异常
- 不通电
- 通电不工作
- 111100000000
- No Power (display or illumination does not work
- 无电
- 111100000000
- No Power (display or illumination does not work
