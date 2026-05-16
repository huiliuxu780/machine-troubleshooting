---
name: range-hood-07-v1-0-button-problem
description: Use when diagnosing or routing 吸油烟机 - 按键问题 from the enterprise troubleshooting source flow.
entry_keywords: ["吸油烟机", "按键问题", "按键", "触摸", "面板"]
---

# 吸油烟机 - 按键问题

## Source Scope

```yaml
source_batch: batch-04
source_file: zip-new-folder/新建文件夹/07-吸油烟机故障树_V1.0.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_07-吸油烟机故障树_V1.0.md
source_slides: ["Slide 9", "Slide 10", "Slide 12", "Slide 1"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `吸油烟机` with symptoms matching `按键问题` or these source keywords: 按键, 触摸, 面板.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["17E0000000E2", "17O000000000", "17O700000000", "28800000000"]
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
  type: ask
  source_slide: "Slide 9"
  text: "请问照明灯出现了什么问题？"
  needs_source_confirmation: true
- node_id: n002
  type: branch
  source_slide: "Slide 9"
  text: "1."
  needs_source_confirmation: true
- node_id: n003
  type: branch
  source_slide: "Slide 9"
  text: "无法关闭"
  needs_source_confirmation: true
- node_id: n004
  type: action
  source_slide: "Slide 9"
  text: "您可以去当地的服务中心购买新灯泡更换后试一试，或者安排技术人员上门检查"
  needs_source_confirmation: true
- node_id: n005
  type: action
  source_slide: "Slide 9"
  text: "我为您安排技术人员上门检查"
  needs_source_confirmation: true
- node_id: n006
  type: ask
  source_slide: "Slide 9"
  text: "请问照明灯是灯泡式的吗？（如图"
  needs_source_confirmation: true
- node_id: n007
  type: ask
  source_slide: "Slide 9"
  text: "请问有几个灯出现了问题？"
  needs_source_confirmation: true
- node_id: n008
  type: branch
  source_slide: "Slide 9"
  text: "拆灯泡方法"
  needs_source_confirmation: true
- node_id: n009
  type: branch
  source_slide: "Slide 9"
  text: "用一字起从缝隙处将灯泡撬起即可更换"
  needs_source_confirmation: true
- node_id: n010
  type: action
  source_slide: "Slide 9"
  text: "如果用户仍不清楚，可以建议用户在购买配件时询问中心工作人员"
  needs_source_confirmation: true
- node_id: n011
  type: ask
  source_slide: "Slide 9"
  text: "按 照明灯按键，观察一下亮度是否有变化"
  needs_source_confirmation: true
- node_id: n012
  type: branch
  source_slide: "Slide 9"
  text: "照明灯恢复正常"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 吸油烟机 问题"] --> B["路由命中：按键问题"]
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
  target_skill: range-hood-07-v1-0-button-problem
  device_type: 吸油烟机
  issue_type: 按键问题
  dc_code: null
  action_type: dispatch
  video_required: true
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

### Slide 9
- 灯泡
- 其他灯
- 灯不亮
- 请问照明灯出现了什么问题？
- 1.
- 闪烁
- 2.
- 自动打开
- 3.
- 无法关闭
- 您可以去当地的服务中心购买新灯泡更换后试一试，或者安排技术人员上门检查
- 我为您安排技术人员上门检查
- 请问照明灯是灯泡式的吗？（如图
- 请问有几个灯出现了问题？
- 拆灯泡方法
- 用一字起从缝隙处将灯泡撬起即可更换
- 如果用户仍不清楚，可以建议用户在购买配件时询问中心工作人员
- 沿着这里撬开
- 照明灯异常
- 17O000000000
- Problems with
- lighting
- 照明灯问题
- 吸力不足

### Slide 10
- 有钥匙图标
- 程序按键被锁住了，您先按住钥匙按键
- 5
- 秒，钥匙消失后，就可以使用机器
- 请问显示屏上是否
- 有钥匙
- 图标？
- 没有声音
- 没
- 电
- 有
- 电
- 请您检查一下厨房里其他插座是否有电？
- 建议您请专业的电工或者物业检查家中的电源
- 我为您安排技术人员上门检查
- 按键无反应
- 请问按下按键有声音吗？
- 有声音
- 请您检查机器的操作面板上是否有水渍或者脏污，用干的软布擦拭
- 干净
- 再重新使用
- 没有
- 钥匙图标
- 吸力不足

### Slide 12
- 自动开启
- 请您按下关机键或者自动通风键可以取消自动通风
- 我为您安排技术人员上门检查
- 请您长按自清洁图标
- 3
- 秒可以退出，如果无法退出，请再次长按
- 3
- 秒，即可退出
- 自动通风
- 机器以小档位的风速每小时运行
- 5
- 分钟，停止
- 55
- 分钟，然后继续工作
- 5
- 分钟，再停止，以此循环工作
- 自清洁功能
