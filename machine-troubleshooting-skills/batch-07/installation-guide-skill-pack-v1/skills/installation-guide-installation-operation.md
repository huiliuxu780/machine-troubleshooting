---
name: installation-guide-installation-operation
description: Use when diagnosing or routing 安装操作指南 - 安装操作 from the enterprise troubleshooting source flow.
entry_keywords: ["安装操作指南", "安装操作", "安装", "拆卸", "操作指南"]
---

# 安装操作指南 - 安装操作

## Source Scope

```yaml
source_batch: batch-07
source_file: zip-new-folder/新建文件夹/各产品组安装操作指南-new.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_各产品组安装操作指南-new.md
source_slides: ["Slide 8", "Slide 5", "Slide 1", "Slide 2"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `安装操作指南` with symptoms matching `安装操作` or these source keywords: 安装, 拆卸, 操作指南.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["HB233ABS1W", "HB313ABS0W"]
action_markers:
  acc_or_phone_resolution: false
  dispatch_or_onsite: true
  transfer_or_specialist: true
  video_required_or_mentioned: false
  user_acceptance_branch: true
```

## Reference Files

```yaml
reference_files:
- path: "source-ppts/raw/zip-new-folder/新建文件夹/各产品组安装操作指南-2026.01 (1).pdf"
  file_type: "pdf"
  parse_status: "parsed_basic_pdf_text"
  extracted_text: "source-ppts/extracted-references/zip-new-folder_新建文件夹_各产品组安装操作指南-2026.01_1_.md"
```

Reference files are linked for traceability. XLSX files and many PDFs have extracted Markdown under `source-ppts/extracted-references/`; PNG files may be metadata-only. Code meanings still require business validation before production use.

## Source-Derived Decision Nodes

```yaml
decision_nodes:
- node_id: n001
  type: ask
  source_slide: "Slide 8"
  text: "请问橱柜"
  needs_source_confirmation: true
- node_id: n002
  type: branch
  source_slide: "Slide 8"
  text: "的散热孔"
  needs_source_confirmation: true
- node_id: n003
  type: ask
  source_slide: "Slide 8"
  text: "开好了吗？"
  needs_source_confirmation: true
- node_id: n004
  type: branch
  source_slide: "Slide 8"
  text: "开好了"
  needs_source_confirmation: true
- node_id: n005
  type: ask
  source_slide: "Slide 8"
  text: "请问有没有在相邻的橱柜里安装好电源插座"
  needs_source_confirmation: true
- node_id: n006
  type: branch
  source_slide: "Slide 8"
  text: "由于有些烤箱需要"
  needs_source_confirmation: true
- node_id: n007
  type: ask
  source_slide: "Slide 8"
  text: "安的，请问您是按照机器规格做的吗？"
  needs_source_confirmation: true
- node_id: n008
  type: ask
  source_slide: "Slide 8"
  text: "请问"
  needs_source_confirmation: true
- node_id: n009
  type: ask
  source_slide: "Slide 8"
  text: "已经做完保洁了吗？为防止装修粉尘落入机器导致机器受损，建议保洁之后再预约安装"
  needs_source_confirmation: true
- node_id: n010
  type: action
  source_slide: "Slide 8"
  text: "这个规格确实不能安装，请您先联系电工调整哦"
  needs_source_confirmation: true
- node_id: n011
  type: branch
  source_slide: "Slide 8"
  text: "此外，为"
  needs_source_confirmation: true
- node_id: n012
  type: action
  source_slide: "Slide 8"
  text: "防止装修粉尘落入机器导致机器受损，建议保洁之后再安装哦"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 安装操作指南 问题"] --> B["路由命中：安装操作"]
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
  target_skill: installation-guide-installation-operation
  device_type: 安装操作指南
  issue_type: 安装操作
  dc_code: null
  action_type: dispatch
  video_required: false
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

### Slide 8
- 厨电安装操作指南
- -
- 洗碗机
- Page 2
- 请问橱柜
- 的散热孔
- 开好了吗？
- 开好了
- 请问有没有在相邻的橱柜里安装好电源插座
- 由于有些烤箱需要
- 16
- 安的插座，有些需要
- 10
- 安的，请问您是按照机器规格做的吗？
- 请问
- 已经做完保洁了吗？为防止装修粉尘落入机器导致机器受损，建议保洁之后再预约安装
- 这个规格确实不能安装，请您先联系电工调整哦
- 此外，为
- 防止装修粉尘落入机器导致机器受损，建议保洁之后再安装哦
- 备注：如果用户要求上门更换面板，可以安排上门设计服务
- 在相邻橱柜中安装好了
- 规格正确
- 不清楚
- 建议您先确认一下，如果规格不合适的话，请您先联系电工调整一下再为您安装

### Slide 5
- 1.
- 可以拆卸的吊顶
- 请问您家的吊顶
- 是可以拆卸的还是不可拆卸
- 的？
- 一般铝扣板可以拆卸，石膏板不能拆卸
- 派工
- 2.
- 不可以拆卸的吊顶
- 请问吊顶封闭好了吗？
- 3.
- 烟管已经预埋好
- 4.
- 烟管直接排室外
- 5.
- 用户不清楚
- 吊顶封闭好了
- 不清楚是否封闭好
- 吊顶还未封闭好
- 烟管已预埋好
- 请问吊顶上预留烟孔了吗？
- 吊顶孔已经留好
- 上门前能开好孔
- 用户要求工程师上门开孔

### Slide 1
- 机器进水需要有一个水龙头，您可以从工程师处直接购买，或者您自己提前备一个。您看是让师傅带上吗？
- 请问是西门子
- 博世能用的吗？（也可以这样问：请问规格是出水口带三圈以上外螺纹六分口径的吗？
- 建议您从工程师处购买原厂配件，品质更有保障
- 我们让工程师带水龙头备用，用到的话您支付材料费即可。工程师会出示收费明细，请您核对后支付
- 工程师上门会为您确认，也会带上转接头和水龙头备用，用到的话收费。工程师会出示收费明细，请您核对后再支付
- 好的，您准备一个西门子
- 博世能用的就可以了。（也可以这样说：您准备一个规格是出水口带三圈以上外螺纹六分口径的就可以了
- 已经帮您备注了，如用到材料收取材料费。工程师会出示收费明细，请您核对后再支付
- 工程师上门会为您确认，也会带上转接头和水龙头备用，用到的话收费。工程师会出示收费明细，请您核对后再支付
- 用户已准备好
- 用户
- 自备
- 有，不确定是否能用
- 工程师带上门
- 是的
- 我为您安排工程师上门
