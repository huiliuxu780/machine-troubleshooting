---
name: microwave-oven-display-error
description: Use when diagnosing or routing 微波炉 - 显示异常 from the enterprise troubleshooting source flow.
entry_keywords: ["微波炉", "显示异常", "显示异常", "故障代码", "E代码", "E 代码", "异常显示", "显示"]
---

# 微波炉 - 显示异常

## Source Scope

```yaml
source_batch: batch-05
source_file: zip-new-folder/新建文件夹/15-微波炉故障树_V1.0.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_15-微波炉故障树_V1.0.md
source_slides: ["Slide 16", "Slide 1", "Slide 2", "Slide 3"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `微波炉` with symptoms matching `显示异常` or these source keywords: 显示异常, 故障代码, E代码, E 代码, 异常显示, 显示.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["111100000000", "11A200000000", "130000000000", "13X600000000"]
action_markers:
  acc_or_phone_resolution: false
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
  source_slide: "Slide 16"
  text: "请问显示屏上有什么显示？"
  needs_source_confirmation: true
- node_id: n002
  type: branch
  source_slide: "Slide 16"
  text: "提醒设置北京时间"
  needs_source_confirmation: true
- node_id: n003
  type: branch
  source_slide: "Slide 16"
  text: "声音问题"
  needs_source_confirmation: true
- node_id: n004
  type: action
  source_slide: "Slide 16"
  text: "圆盘转不动"
  needs_source_confirmation: true
- node_id: n005
  type: branch
  source_slide: "Slide 16"
  text: "显示异常"
  needs_source_confirmation: true
- node_id: n006
  type: ask
  source_slide: "Slide 16"
  text: "请您按一下机器上的时钟按键，看是否有显示？"
  needs_source_confirmation: true
- node_id: n007
  type: branch
  source_slide: "Slide 16"
  text: "黑屏"
  needs_source_confirmation: true
- node_id: n008
  type: action
  source_slide: "Slide 16"
  text: "之前您只是关闭了时钟显示，建议您观察使用，有需要请再联系我们"
  needs_source_confirmation: true
- node_id: n009
  type: ask
  source_slide: "Slide 16"
  text: "请问机器门打开后，照明灯亮不亮？"
  needs_source_confirmation: true
- node_id: n010
  type: action
  source_slide: "Slide 16"
  text: "跳转至“不通电”"
  needs_source_confirmation: true
- node_id: n011
  type: action
  source_slide: "Slide 16"
  text: "我为您安排技术人员上门检查"
  needs_source_confirmation: true
- node_id: n012
  type: branch
  source_slide: "Slide 16"
  text: "不亮"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 微波炉 问题"] --> B["路由命中：显示异常"]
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
  target_skill: microwave-oven-display-error
  device_type: 微波炉
  issue_type: 显示异常
  dc_code: null
  action_type: dispatch
  video_required: false
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

### Slide 16
- 微波炉
- M
- 请问显示屏上有什么显示？
- 提醒设置北京时间
- 电器处于演示模式，同时按住
- Start
- 开始）和
- Stop
- 停止）按键约
- 7
- 秒钟，退出延时模式
- 电器处于演示模式，断开电源，重新连接，按住钥匙按键，直至钥匙符号出现在显示屏中，且冒号停止闪烁，在
- 4
- 秒内按下钥匙键退出演示模式
- 000
- 微波烤箱：电器可以设置，不能加热，冒号闪烁
- 显示故障代码（请备注故障代码
- 不
- 工作
- 加热异常
- 声音问题
- 圆盘转不动
- 烧烤功能异常
- 门打不开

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
