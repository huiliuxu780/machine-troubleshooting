---
name: washer-dryer-door-problem
description: Use when diagnosing or routing 洗衣机/洗干一体机 - 门问题 from the enterprise troubleshooting source flow.
entry_keywords: ["洗衣机/洗干一体机", "门问题", "门打不开", "门关不上", "门关不严", "门体", "门"]
---

# 洗衣机/洗干一体机 - 门问题

## Source Scope

```yaml
source_batch: batch-08
source_file: zip-new-folder/新建文件夹/壁挂式洗衣机故障树_V1.0.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_壁挂式洗衣机故障树_V1.0.md
source_slides: ["Slide 1", "Slide 6", "Slide 14", "Slide 3"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `洗衣机/洗干一体机` with symptoms matching `门问题` or these source keywords: 门打不开, 门关不上, 门关不严, 门体, 门.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["111100000000", "11A200000000", "160100X16000", "17E000000Y31", "6902Y4000000"]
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
  []
```

Reference files are linked for traceability. XLSX files and many PDFs have extracted Markdown under `source-ppts/extracted-references/`; PNG files may be metadata-only. Code meanings still require business validation before production use.

## Source-Derived Decision Nodes

```yaml
decision_nodes:
- node_id: n001
  type: branch
  source_slide: "Slide 1"
  text: "热气、白烟、焦糊味"
  needs_source_confirmation: true
- node_id: n002
  type: action
  source_slide: "Slide 1"
  text: "不工作：通电筒不转"
  needs_source_confirmation: true
- node_id: n003
  type: action
  source_slide: "Slide 6"
  text: "我为您安排工程师上门检查"
  needs_source_confirmation: true
- node_id: n004
  type: branch
  source_slide: "Slide 6"
  text: "门推到位，但不工作"
  needs_source_confirmation: true
- node_id: n005
  type: action
  source_slide: "Slide 6"
  text: "跳转：不工作：通电不工作（含不进水"
  needs_source_confirmation: true
- node_id: n006
  type: ask
  source_slide: "Slide 14"
  text: "请问是程序结束后门打不开，还是中途想打开门？"
  needs_source_confirmation: true
- node_id: n007
  type: branch
  source_slide: "Slide 14"
  text: "程序结束后"
  needs_source_confirmation: true
- node_id: n008
  type: ask
  source_slide: "Slide 14"
  text: "请问显示屏上有钥匙符号吗？"
  needs_source_confirmation: true
- node_id: n009
  type: action
  source_slide: "Slide 14"
  text: "这是机器开启了儿童锁功能，请您提供机器型号，我指导您取消就可以了"
  needs_source_confirmation: true
- node_id: n010
  type: branch
  source_slide: "Slide 14"
  text: "显示童锁符号"
  needs_source_confirmation: true
- node_id: n011
  type: action
  source_slide: "Slide 14"
  text: "机器有安全保护功能，当机器内部水位、温度、转数较高时无法开门"
  needs_source_confirmation: true
- node_id: n012
  type: action
  source_slide: "Slide 14"
  text: "建议等程序结"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 洗衣机/洗干一体机 问题"] --> B["路由命中：门问题"]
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
  target_skill: washer-dryer-door-problem
  device_type: 洗衣机/洗干一体机
  issue_type: 门问题
  dc_code: null
  action_type: dispatch
  video_required: false
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

### Slide 1
- 洗衣机、洗干一体机故障树
- 不工作：不通电
- 异味
- 不工作：通电不工作（含不进水
- 热气、白烟、焦糊味
- 不工作：通电筒不转
- 其它问题
- 洗不干净
- 不工作：门关不上
- 其它问题
- 不加热
- 不工作：中途停机
- 其它问题
- 进水少
- 声音问题：声音大、异响
- 其它问题
- 衣物变形
- 声音问题：震动
- 大
- 其它问题
- 衣物洗坏
- 不脱水、不排水
- 其它问题
- 衣物变色

### Slide 6
- 如果门没有推到位会关不好。您可以将机器门稍微往上提一提，再往里推一下，听到咔一声就表示关好了
- 我为您安排工程师上门检查
- 需要配件解决
- 门推不倒位
- 门关不好
- 我为您安排工程师上门检查
- 需要配件解决
- 160100X16000/Mechanical damage/ Window / Door
- 门或者门窗损坏
- 用户不接受门提一提才能关好
- 160100X16000/Mechanical damage/ Window / Door
- 门或者门窗损坏
- 返回目录
- 门推到位，但不工作
- 跳转：不工作：通电不工作（含不进水
- 160100X16000/Mechanical damage/ Window / Door
- 门或者门窗损坏
- 不工作
- -
- 门关不上

### Slide 14
- 请问是程序结束后门打不开，还是中途想打开门？
- 程序结束后
- 中途想开门
- 请问显示屏上有钥匙符号吗？
- 这是机器开启了儿童锁功能，请您提供机器型号，我指导您取消就可以了
- 有钥匙符号
- 无钥匙符号
- 17E000000Y31-
- Error: “Childproof lock” symbol
- 显示童锁符号
- 机器有安全保护功能，当机器内部水位、温度、转数较高时无法开门
- 建议等程序结
- 束后再开门
- 客户接受
- 机器有安全保护功能，当筒内水位、温度、转数较高时无法开门，建议等来电后，程序运行结束再开门
- 建议您将机器通电后，旋钮转到任意一个程序上，然后再开门
- 提醒：可能是安装机器试机时，程序没有完整运行结束就被关闭了，导致门锁没有被释放，重新选择程序释放门锁后就能打开门
- 新机首次使用门打不开
- 6902Y4000000-Door blocked (cannot be opened
- 门打不开
- 临时替代
