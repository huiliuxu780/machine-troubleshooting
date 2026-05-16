---
name: washer-dryer-water-leak
description: Use when diagnosing or routing 洗衣机/洗干一体机 - 漏水 from the enterprise troubleshooting source flow.
entry_keywords: ["洗衣机/洗干一体机", "漏水", "漏水", "积水", "冷凝水"]
---

# 洗衣机/洗干一体机 - 漏水

## Source Scope

```yaml
source_batch: batch-06
source_file: zip-new-folder/新建文件夹/5.洗衣机、洗干一体机故障树_V1.01.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_5.洗衣机_洗干一体机故障树_V1.01.md
source_slides: ["Slide 1", "Slide 14", "Slide 36", "Slide 31"]
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `洗衣机/洗干一体机` with symptoms matching `漏水` or these source keywords: 漏水, 积水, 冷凝水.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: ["A2C300000000", "A50100000000", "A50100143000", "A50100X16000"]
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
  type: branch
  source_slide: "Slide 1"
  text: "烘干问题:不烘干/程序不运行"
  needs_source_confirmation: true
- node_id: n002
  type: action
  source_slide: "Slide 1"
  text: "不工作：通电筒不转"
  needs_source_confirmation: true
- node_id: n003
  type: branch
  source_slide: "Slide 14"
  text: "不密封"
  needs_source_confirmation: true
- node_id: n004
  type: ask
  source_slide: "Slide 14"
  text: "漏水后地面可能湿滑，请您注意安全，防止滑倒。请您看看是哪个位置漏水？水龙头处，料盒处、门圈处还是底部？"
  needs_source_confirmation: true
- node_id: n005
  type: branch
  source_slide: "Slide 14"
  text: "龙头处漏水"
  needs_source_confirmation: true
- node_id: n006
  type: ask
  source_slide: "Slide 14"
  text: "请打开机门检查密封圈（橡胶圈）是否损坏？"
  needs_source_confirmation: true
- node_id: n007
  type: ask
  source_slide: "Slide 14"
  text: "请您看一下地漏处是否有水？"
  needs_source_confirmation: true
- node_id: n008
  type: branch
  source_slide: "Slide 14"
  text: "料盒处漏水"
  needs_source_confirmation: true
- node_id: n009
  type: action
  source_slide: "Slide 14"
  text: "请您暂时不要使用机器，关闭水龙头（或进水阀门）我们会安排工程师上门检查"
  needs_source_confirmation: true
- node_id: n010
  type: branch
  source_slide: "Slide 14"
  text: "原因"
  needs_source_confirmation: true
- node_id: n011
  type: action
  source_slide: "Slide 14"
  text: "可能是您放入过量的洗衣液或者使用了高泡洗衣液，建议您用单脱水将水排掉，单脱水程序结束后，再运行一次"
  needs_source_confirmation: true
- node_id: n012
  type: branch
  source_slide: "Slide 14"
  text: "90"
  needs_source_confirmation: true
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 洗衣机/洗干一体机 问题"] --> B["路由命中：漏水"]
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
  target_skill: washer-dryer-water-leak
  device_type: 洗衣机/洗干一体机
  issue_type: 漏水
  dc_code: null
  action_type: dispatch
  video_required: true
  variables: {}
  needs_source_confirmation: true
```

## Source Excerpt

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
- 同时有：门打不开、异响、声音大
- 其它问题:边进水边排水/一直进水（进水不停
- 显示异常/报警：钥匙符号、故障代码、故障信号、黑屏
- 同时有：门打不开
- 其它问题:iDos不能自动投放
- 门打不开
- 其它问题:洗涤剂有残留

### Slide 14
- 漏水
- 不密封
- 漏水后地面可能湿滑，请您注意安全，防止滑倒。请您看看是哪个位置漏水？水龙头处，料盒处、门圈处还是底部？
- 龙头处漏水
- 请打开机门检查密封圈（橡胶圈）是否损坏？
- 请您看一下地漏处是否有水？
- 料盒处漏水
- 请您暂时不要使用机器，关闭水龙头（或进水阀门）我们会安排工程师上门检查
- 原因
- 可能是您放入过量的洗衣液或者使用了高泡洗衣液，建议您用单脱水将水排掉，单脱水程序结束后，再运行一次
- 90
- 度筒清洁。建议您下次选择包装上明确写 出
- “
- 低泡
- ”
- 的洗涤产品
- 提醒
- 洗涤产品的表面明确写“低泡”字样才是低泡型，易漂洗不等于低泡。（如图
- 门圈处漏水
- 请您暂时不要使用机器，我们会安排工程师上门检查
- 需要配件解决
- A50100X16000-
- Water leak at the window / door
- 门

### Slide 36
- 版本记录
- 版本号
- 更新记录
- 变更人
- 生效日期
- V1.0
- 文件更新，适配
- CORN
- 系统，更新维护引导逻辑及诊断代码
- DC
- 张永
- 2023
- 年
- 7
- 月
- 1
- 日
