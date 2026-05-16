---
name: washer-dryer-button-problem
description: Use when diagnosing or routing 洗衣机/洗干一体机 - 按键问题 from the enterprise troubleshooting source flow.
entry_keywords: ["洗衣机/洗干一体机", "按键问题", "按键", "触摸", "面板"]
---

# 洗衣机/洗干一体机 - 按键问题

## Source Scope

```yaml
source_batch: batch-06
source_file: zip-new-folder/新建文件夹/5.洗衣机、洗干一体机故障树_V1.01.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_5.洗衣机_洗干一体机故障树_V1.01.md
source_slides: ["Slide 16", "Slide 11", "Slide 1", "Slide 2"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `洗衣机/洗干一体机` with symptoms matching `按键问题` or these source keywords: 按键, 触摸, 面板.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["111100000000", "11A200000000", "130000000000", "1500H8000000", "160100X13000", "17E000000000", "17E000000Y31", "17F000000000"]
action_markers:
  acc_or_phone_resolution: true
  dispatch_or_onsite: true
  transfer_or_specialist: false
  video_required_or_mentioned: true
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
  source_slide: "Slide 16"
  text: "请问所有按键都没反应还是个别按键？"
  needs_source_confirmation: true
- node_id: n002
  type: branch
  source_slide: "Slide 16"
  text: "所有按键无反应"
  needs_source_confirmation: true
- node_id: n003
  type: action
  source_slide: "Slide 16"
  text: "可能是按键表面有水渍，请您先用干抹布擦一擦，单指操作，尽量避免其它手指或手掌靠近触摸屏，长按开始按键，听到门锁上锁后再松手（如图示"
  needs_source_confirmation: true
- node_id: n004
  type: ask
  source_slide: "Slide 16"
  text: "可能是开启了童锁功能，解除童锁就能正常操作了，请问显示屏上有钥匙符号吗？"
  needs_source_confirmation: true
- node_id: n005
  type: action
  source_slide: "Slide 16"
  text: "请您提供机器型号，我可以在线指导解锁。您也可以参考说明书进行解锁"
  needs_source_confirmation: true
- node_id: n006
  type: branch
  source_slide: "Slide 16"
  text: "没有钥匙符号"
  needs_source_confirmation: true
- node_id: n007
  type: action
  source_slide: "Slide 16"
  text: "我为您安排工程师上门检查"
  needs_source_confirmation: true
- node_id: n008
  type: branch
  source_slide: "Slide 16"
  text: "损坏"
  needs_source_confirmation: true
- node_id: n009
  type: action
  source_slide: "Slide 16"
  text: "我为您安排工程师上门维修"
  needs_source_confirmation: true
- node_id: n010
  type: ask
  source_slide: "Slide 11"
  text: "请问有什么代码显示或有什么灯在闪烁？"
  needs_source_confirmation: true
- node_id: n011
  type: branch
  source_slide: "Slide 11"
  text: "黑屏"
  needs_source_confirmation: true
- node_id: n012
  type: action
  source_slide: "Slide 11"
  text: "跳转到“显示"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 洗衣机/洗干一体机 问题"] --> B["路由命中：按键问题"]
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
  target_skill: washer-dryer-button-problem
  device_type: 洗衣机/洗干一体机
  issue_type: 按键问题
  dc_code: null
  action_type: dispatch
  video_required: true
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

### Slide 16
- 按键异常
- 请问所有按键都没反应还是个别按键？
- 所有按键无反应
- 可能是按键表面有水渍，请您先用干抹布擦一擦，单指操作，尽量避免其它手指或手掌靠近触摸屏，长按开始按键，听到门锁上锁后再松手（如图示
- 需要配件解决
- 1
- 、个别按键无反应
- 2
- 、有时有反应，有时没反应
- 可能是开启了童锁功能，解除童锁就能正常操作了，请问显示屏上有钥匙符号吗？
- 请您提供机器型号，我可以在线指导解锁。您也可以参考说明书进行解锁
- 操作：参考洗衣机童锁及控制面板汇总
- 有钥匙符号
- 没有钥匙符号
- 我为您安排工程师上门检查
- 需要配件解决
- 不能复位
- 卡住
- 损坏
- 我为您安排工程师上门维修
- 需要配件解决
- 提醒：无法解除童锁或无法提供型号请告知：解锁方法很简单，我们在网上有指导解锁的视频，您关注微信公众号，输入“解除童锁”就能看到
- 160100X13000-Mechanical damage, button
- 按键结构损坏

### Slide 11
- 显示异常
- 提醒：无法解除童锁或无法提供型号请告知：发送短信查看视频链接
- 临时替代
- DC
- 17-
- 显示故障代码
- 故障信号
- 返回目录
- 请问有什么代码显示或有什么灯在闪烁？
- 您的机器被开启了童锁功能，取消童锁功能后机器就能正常工作了
- 黑屏
- 跳转到“显示
- E
- 开头的故障代码”
- E
- 代码
- 转至不工作
- -
- 不通电
- 钥匙符号
- 我为您安排工程师上门检查
- 需要配件解决
- 1
- 、故障代码显示一半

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
