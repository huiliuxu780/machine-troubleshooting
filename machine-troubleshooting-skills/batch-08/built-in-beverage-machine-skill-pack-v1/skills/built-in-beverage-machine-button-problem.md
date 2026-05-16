---
name: built-in-beverage-machine-button-problem
description: Use when diagnosing or routing 嵌饮机 - 按键问题 from the enterprise troubleshooting source flow.
entry_keywords: ["嵌饮机", "按键问题", "按键", "触摸", "面板"]
---

# 嵌饮机 - 按键问题

## Source Scope

```yaml
source_batch: batch-08
source_file: zip-new-folder/新建文件夹/嵌饮机故障树 V_1.00.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_嵌饮机故障树_V_1.00.md
source_slides: ["Slide 2", "Slide 8", "Slide 12", "Slide 14"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `嵌饮机` with symptoms matching `按键问题` or these source keywords: 按键, 触摸, 面板.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["126000000000", "160100XE8000", "17E000000E04", "17E000000E07", "17E000000E12", "17E000000E13", "17E000000E16", "17E000000E18", "17E000000E21", "190000000000", "E000000E01", "E000000E02", "E000000E03", "E000000E05", "E000000E06", "E000000E08", "E000000E09", "E000000E11", "E000000E14", "E000000E15", "E000000E17", "E000000E19"]
action_markers:
  acc_or_phone_resolution: false
  dispatch_or_onsite: true
  transfer_or_specialist: false
  video_required_or_mentioned: false
  user_acceptance_branch: false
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
  source_slide: "Slide 8"
  text: "请问显示屏上冰水图标"
  needs_source_confirmation: true
- node_id: n002
  type: branch
  source_slide: "Slide 8"
  text: "或按键"
  needs_source_confirmation: true
- node_id: n003
  type: ask
  source_slide: "Slide 8"
  text: "亮不亮？"
  needs_source_confirmation: true
- node_id: n004
  type: branch
  source_slide: "Slide 8"
  text: "不亮"
  needs_source_confirmation: true
- node_id: n005
  type: action
  source_slide: "Slide 8"
  text: "请您长按“冰水”键"
  needs_source_confirmation: true
- node_id: n006
  type: branch
  source_slide: "Slide 8"
  text: "秒，重新激活冰水功能"
  needs_source_confirmation: true
- node_id: n007
  type: action
  source_slide: "Slide 8"
  text: "秒，激活冰水功能，再观察使用"
  needs_source_confirmation: true
- node_id: n008
  type: branch
  source_slide: "Slide 8"
  text: "闪烁"
  needs_source_confirmation: true
- node_id: n009
  type: action
  source_slide: "Slide 8"
  text: "派工"
  needs_source_confirmation: true
- node_id: n010
  type: ask
  source_slide: "Slide 12"
  text: "请问是哪个出水模式下出现的异味"
  needs_source_confirmation: true
- node_id: n011
  type: branch
  source_slide: "Slide 12"
  text: "常温模式"
  needs_source_confirmation: true
- node_id: n012
  type: branch
  source_slide: "Slide 12"
  text: "所有模式"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 嵌饮机 问题"] --> B["路由命中：按键问题"]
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
  target_skill: built-in-beverage-machine-button-problem
  device_type: 嵌饮机
  issue_type: 按键问题
  dc_code: null
  action_type: dispatch
  video_required: false
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

### Slide 2
- 出水不稳定（水量或大或小
- 声音问题
- 热水温度不够
- 异常显示或图标（含
- E
- 代码
- 不工作
- _
- 不通电
- 灯异常
- TDS
- 异常
- 提醒滤芯到期
- 不制冷（含不出冰水
- 异味
- 不出水
- 显示屏
- 按键异常
- 异物
- 杯满即停

### Slide 8
- 不制冷（不出冰水
- 请问显示屏上冰水图标
- 或按键
- 亮不亮？
- 不亮
- 亮
- 126000000000
- Temperature too high / no cooling
- 请您长按“冰水”键
- 3
- 秒后关闭，再长按“冰水”键
- 3
- 秒，重新激活冰水功能
- 请您长按“冰水”键
- 3
- 秒，激活冰水功能，再观察使用
- 提醒
- 开启“冰水”功能后，“冰水” 按键会持续闪烁直至完成制冰
- 待制冰水完成
- 126000000000
- Temperature too high / no cooling
- 126000000000
- Temperature too high / no cooling
- 17E000000E18

### Slide 12
- 异味
- Internal
- 请问是哪个出水模式下出现的异味
- 常温模式
- 所有模式
- 请您查询一下复合滤芯是否快要到期了？（通过操作面板或小程序端均可查看
- 请您准备一个
- 2
- 升的容器放置在出水口下方，选择常温模式的连续出水，等放水结束后重新制水。如果还有异味，我为您安排工程师上门检测
- 热水模式
- 复合滤芯已接近饱和，建议你尽快更换滤芯
- 我稍后给你发送一个短信，您可以直接在官方微信商城购买滤芯
- 显示剩余
- 20%
- 以内
- 建议运行自清洁，对机器内部管路进行清洗，可以反复多冲洗几次
- ×3
- 直到异味减弱或消失
- 同时提醒您，保持机器不要断电，如果超过
- 7
- 天不用热水，都需要执行自清洁程序
