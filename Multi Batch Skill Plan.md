# 多批次机器排障 Skill 转化方案

## 1. 目标

将企业内部各类家电/智能设备的故障树 PPT 转化为 Agent 可执行的 Skill Pack，实现：

- 原始业务规则与分支逻辑保留
- 统一 Skill 结构和执行字段
- 支持多批次管理和批量扩展
- 接入 Codex / 内部 Agent，支持自动排障

## 2. 输入

- 多个设备/业务的 PPT（故障树/热线咨询）
- PPT 中包含的节点：
  - 不通电 / 不工作 / 不加热 / 不制冷
  - 显示异常 / E 代码
  - 烹饪 / 加热 / 制冷 / 清洗 / 出水 / 噪音等业务动作
  - 门 / 抽屉 / 按键 / 风扇 / 附件等操作问题
  - ACC / 派工 / 视频 / 用户接受 / 不接受标识

## 3. 转化流程

### 3.1 识别故障入口

根据 PPT 目录和业务节点提取主入口。

示例：

- 冰箱：不通电 / 不制冷 / 报警 / 噪音
- 微波炉：不通电 / 不加热 / 门打不开 / 圆盘不转
- 智能咨询：账号 / 配对 / APP 连接 / 离线

### 3.2 主路由 Skill

判断用户问题类型，路由到对应子流程 Skill。

```yaml
name: refrigerator-router
description: 主路由 Skill，将用户问题分发至对应子流程
entry_keywords: ["冰箱", "不制冷", "报警", "压缩机"]
```

### 3.3 子流程 Skill

每个故障入口单独 Skill。

```yaml
name: refrigerator-no-cooling
description: 冰箱通电但不制冷的诊断流程
entry_keywords: ["不制冷", "冷冻室", "冷藏室", "保鲜室"]
```

子流程 Skill 应包含：

- 适用 / 不适用场景
- 用户收集信息
- 分支判断
- DC / ACC / 派工 / 视频字段
- 操作流程（Mermaid 流程图）
- 变量记录
- 常见问题话术

### 3.4 字段规范

- DC 代码：`dc_code`
- ACC：`action_type: acc`
- 派工：`action_type: dispatch`
- 视频：`video_required: true/false`

变量示例：

```yaml
variable_name: power_status
type: boolean
description: 电源是否正常
```

### 3.5 批次管理

每批次生成一个总 Skill Pack。

总包包含：

- `README.md`
- `global-router.md`
- `global-data-contract.md`
- `batch-coverage-map.md`
- `codex-batch-instruction.md`

每个设备独立 Skill Pack，可单独调用。

## 4. 输出结构

```text
machine-troubleshooting-skills/
  batch-01/
    refrigerator-skill-pack-v1/
    warming-drawer-skill-pack-v1/
  batch-02/
    disinfection-cabinet-skill-pack-v1/
    vacuum-cleaner-skill-pack-v1/
  shared/
    dispatch-rules.md
    acc-rules.md
    dc-code-rules.md
    agent-execution-rules.md
```

## 5. 后续扩展

- 新设备 PPT -> 按相同流程拆分 Skill Pack
- 补充 E 代码、视频、配件、型号字段
- 可将 Markdown Skill 转 JSON/YAML 用于自动化执行

## 6. 对应 Skill

````markdown
---
name: multi-batch-skill-router
description: 主路由 Skill，分发用户输入至不同设备/业务子流程 Skill
entry_keywords: ["冰箱", "微波炉", "烤箱", "消毒柜", "洗碗机", "干衣机", "吸尘器", "厨师机", "打蛋器", "加热破壁机", "微蒸烤", "晶御智能"]
version: 1.0
---

# Multi-batch Skill Router

## 路由逻辑

- 输入文本匹配关键词
- 路由至对应子流程 Skill

示例：

- "冰箱不制冷" -> refrigerator-no-cooling
- "微波炉门打不开" -> microwave-door-problem
- "消毒柜按键不响应" -> disinfection-cabinet-button-problem

## 字段

```yaml
- variable_name: device_type
  type: string
  description: 用户输入的设备类型
- variable_name: issue_type
  type: string
  description: 用户描述的故障类型
```

输出示例：

```yaml
output:
  target_skill: refrigerator-no-cooling
  variables:
    device_type: "冰箱"
    issue_type: "不制冷"
```
````
