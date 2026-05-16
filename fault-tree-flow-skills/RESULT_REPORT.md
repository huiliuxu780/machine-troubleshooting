# 故障流程图型 Skill 结果报告

生成日期：2026-05-16

## 结论

本次方案成立，可以作为“给其他 agent 用的故障流程图事实层”使用。

已落地的产物是独立的 Markdown + Mermaid 流程图包，不再把排障执行规则、客服话术、收集用户信息模板混入给其他 agent 的参考材料。它和当前正在跑的执行型 skill 保持隔离：新入口为 `codex-skills/fault-tree-flow-map/SKILL.md`，数据目录为 `fault-tree-flow-skills/`，原 `codex-skills/multi-batch-machine-troubleshooting/` 未被修改。

## 方案评估

### 1. 形态选择

采用 Markdown + Mermaid 是符合原始“流程图格式”的做法。相比纯 YAML/JSON，它更适合 agent 直接阅读和理解节点关系，也保留了人工审查时的可视化语义。

最终每个故障条目包含：

- Frontmatter：设备、故障、来源、触发词、确认状态。
- `## Trigger Keywords`：只保留路由触发词。
- `## Flow`：核心 Mermaid `flowchart TD`。
- `## Results`：结果节点、结果类型、DC Code、视频标记。
- `## Source Trace`：来源 PPT、原抽取文本、原生成 skill。

### 2. 隔离效果

隔离目标达成：

- 新 skill 只读 `fault-tree-flow-skills/`。
- 新 skill 明确禁止把 Mermaid 节点转换成客服话术。
- 新 skill 明确保留 `needs_source_confirmation: true`，不把未验证 PPT 连线当成生产确认关系。
- 原执行型 skill 和原 batch 目录没有被本次报告前的验证修改。

### 3. 内容边界

当前 flow 文件只保留“节点关系、触发词、结果、来源追踪”。已排除以下执行型内容：

- `Talk Tracks`
- `User Information To Collect`
- `Operating Rules`
- 常见话术前缀，如 `请问`、`请您`、`建议您`、`我为您`

注意：部分节点本身来自 PPT 文本，仍可能包含业务动作描述，例如“派工”“ACC”“联系物业”等。这些保留为结果/动作语义，不作为对用户表达的话术。

## 产物清单

新增入口 skill：

- `codex-skills/fault-tree-flow-map/SKILL.md`

新增生成脚本：

- `scripts/generate_fault_tree_flow_skills.py`

新增流程图包：

- `fault-tree-flow-skills/README.md`
- `fault-tree-flow-skills/batch-01/` 到 `fault-tree-flow-skills/batch-09/`
- 共 247 个 `*-flow.md`

批次覆盖：

| Batch | Flow Files |
| --- | ---: |
| batch-01 | 7 |
| batch-02 | 6 |
| batch-03 | 43 |
| batch-04 | 38 |
| batch-05 | 33 |
| batch-06 | 43 |
| batch-07 | 18 |
| batch-08 | 36 |
| batch-09 | 23 |

结果类型统计：

| Result Type | Count |
| --- | ---: |
| dispatch | 198 |
| unknown | 47 |
| acc | 1 |
| transfer | 1 |

所有 247 个 flow 文件都保留：

```yaml
needs_source_confirmation: true
```

## 验证记录

已执行验证命令：

```bash
git status --short --untracked-files=all
git log --oneline -3
find fault-tree-flow-skills -name '*-flow.md' | wc -l
find fault-tree-flow-skills -maxdepth 1 -type d -name 'batch-*' | sort | wc -l
python3 -m py_compile scripts/generate_fault_tree_flow_skills.py
python3 -c '...检查 247 个 flow 文件的 mermaid/result/source trace 结构...'
rg -n "Talk Tracks|User Information To Collect|Operating Rules|一次只问一个排障问题|不得编造源 PPT|客服话术" fault-tree-flow-skills
rg -n "请问|请您|建议您|我为您|为您" fault-tree-flow-skills
git diff --name-only -- codex-skills/multi-batch-machine-troubleshooting machine-troubleshooting-skills/batch-01 ... machine-troubleshooting-skills/batch-09
command -v mmdc
```

验证结果：

- `find ... '*-flow.md' | wc -l`：247。
- batch 目录数量：9。
- Python 语法检查：通过。
- Mermaid 静态结构检查：`checked=247 bad=0`。
- 禁用执行/话术段落检索：无命中。
- 常见话术前缀检索：无命中。
- 原执行型 skill 与原 batch-01 到 batch-09 目录 diff：无命中。
- `mmdc` 未安装，未做 Mermaid 图片渲染验证。

## 风险和限制

1. 当前 Mermaid 连线是保守派生，不等同于 PPT 原始视觉连线。

   原因是当前可用材料主要是 PPT 文本抽取和已生成 child skill，PPT 连接器几何没有完成视觉复核。因此所有 flow 文件仍保持 `needs_source_confirmation: true`。

2. 早期 `batch-01` 和 `batch-02` 的来源结构不如 `batch-03` 到 `batch-09` 规范。

   生成脚本对早期手工条目使用 `Source-Confirmed Decision Notes` 顺序派生流程图。它适合 agent 理解流程事实，但不能视为完整分支图。

3. 结果类型统计偏向 `dispatch`。

   这是因为原 child skill 的 action marker 里很多条目存在派工/上门标记。后续如果要做更细的结果拆分，应回到原 PPT 视觉分支逐条校正。

4. Mermaid 未做真实渲染截图。

   本机没有 `mmdc`，所以当前只完成 Markdown/Mermaid 静态结构验证。若后续安装 Mermaid CLI，可补一轮 3 到 10 个样例的图片渲染检查。

## 使用建议

其他 agent 使用时应按以下方式读取：

1. 先打开 `fault-tree-flow-skills/README.md`，用设备名和故障词匹配目标 flow 文件。
2. 再打开对应 `*-flow.md`。
3. 读取 frontmatter 的 `entry_keywords` 和 `needs_source_confirmation`。
4. 读取 Mermaid `flowchart TD`，只把节点当作图谱节点，不当作客服表达。
5. 读取 `## Results` 输出结构化结果。
6. 读取 `## Source Trace` 保留来源可追踪性。

## 最终判断

这套流程图型 skill 已经满足 V1 使用条件：可被其他 agent 作为隔离的故障图谱参考层使用。

它还不满足“生产确认故障树”的条件。要进入生产确认，需要补做 PPT 视觉连线复核、Mermaid 渲染验证，以及对 `unknown` 结果节点的业务校正。
