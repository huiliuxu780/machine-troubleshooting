---
name: installation-guide-door-problem
description: Use when diagnosing or routing 安装操作指南 - 门问题 from the enterprise troubleshooting source flow.
entry_keywords: ["安装操作指南", "门问题", "门打不开", "门关不上", "门关不严", "门体", "门", "请问是西门子"]
---

# 安装操作指南 - 门问题

## Source Scope

```yaml
source_batch: batch-07
source_file: zip-new-folder/新建文件夹/各产品组安装操作指南-new.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_各产品组安装操作指南-new.md
source_slides: ["Slide 1", "Slide 13", "Slide 2", "Slide 3"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `安装操作指南` with symptoms matching `门问题` or these source keywords: 门打不开, 门关不上, 门关不严, 门体, 门, 请问是西门子.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["4008206017"]
action_markers:
  acc_or_phone_resolution: false
  dispatch_or_onsite: false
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
  source_slide: "Slide 1"
  text: "机器进水需要有一个水龙头，您可以从工程师处直接购买，或者您自己提前备一个。您看是让师傅带上吗？"
  needs_source_confirmation: true
- node_id: n002
  type: ask
  source_slide: "Slide 1"
  text: "请问是西门子"
  needs_source_confirmation: true
- node_id: n003
  type: ask
  source_slide: "Slide 1"
  text: "博世能用的吗？（也可以这样问：请问规格是出水口带三圈以上外螺纹六分口径的吗？"
  needs_source_confirmation: true
- node_id: n004
  type: action
  source_slide: "Slide 1"
  text: "建议您从工程师处购买原厂配件，品质更有保障"
  needs_source_confirmation: true
- node_id: n005
  type: action
  source_slide: "Slide 1"
  text: "我们让工程师带水龙头备用，用到的话您支付材料费即可。工程师会出示收费明细，请您核对后支付"
  needs_source_confirmation: true
- node_id: n006
  type: ask
  source_slide: "Slide 1"
  text: "工程师上门会为您确认，也会带上转接头和水龙头备用，用到的话收费。工程师会出示收费明细，请您核对后再支付"
  needs_source_confirmation: true
- node_id: n007
  type: branch
  source_slide: "Slide 1"
  text: "好的，您准备一个西门子"
  needs_source_confirmation: true
- node_id: n008
  type: action
  source_slide: "Slide 1"
  text: "已经帮您备注了，如用到材料收取材料费。工程师会出示收费明细，请您核对后再支付"
  needs_source_confirmation: true
- node_id: n009
  type: ask
  source_slide: "Slide 1"
  text: "有，不确定是否能用"
  needs_source_confirmation: true
- node_id: n010
  type: branch
  source_slide: "Slide 1"
  text: "工程师带上门"
  needs_source_confirmation: true
- node_id: n011
  type: branch
  source_slide: "Slide 1"
  text: "是的"
  needs_source_confirmation: true
- node_id: n012
  type: action
  source_slide: "Slide 1"
  text: "我为您安排工程师上门"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 安装操作指南 问题"] --> B["路由命中：门问题"]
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
  target_skill: installation-guide-door-problem
  device_type: 安装操作指南
  issue_type: 门问题
  dc_code: null
  action_type: transfer
  video_required: false
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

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
- 不是
- 不清楚
- 洗衣机
- 安装指南

### Slide 13
- 电热水器安装指南
- 请问是西门子的电热水器需要安装吗？
- 是的
- 博世品牌
- 请问机器是多少升的？
- 该产品售后服务由博世热力公司提供，请您联系
- 4008206017
- 拨打后按“
- 1”
- 即可报装、报修或咨询
- 60
- 升及以上
- 用户不清楚但要求先上门
- 45
- 升
- -60
- 升（不包含
- 60
- 升
- 小于
- 45
- 升（小厨宝
- 用户不清楚（以后再来电
- 容积大于等于

### Slide 2
- 您的干衣机需要和洗衣机叠加安装吗？
- 我为您安排工程师上门
- 请问机器是什么时候购买的？
- 购买套装有赠送连接件的活动，请您准备好凭证，工程师最迟在预约日期当天早上
- 9
- 点半前与您电话联系，确认上门时间
- 不要
- 要
- 烘干机安装指南
- 上下叠加会使用到连接件，用于固定机器保持稳固，麻烦提供洗衣机和干衣机的型号，方便提前准备配件。（操作：记录型号
- 请问您购买的是洗衣机
- +
- 干衣机两台还是单独一台干衣机？（也可能问购买的是不是套装
- 21
- 年或
- 21
- 年之前购买
- 连接件有两种：带抽拉板的
- 450
- 元，不带抽拉板的
