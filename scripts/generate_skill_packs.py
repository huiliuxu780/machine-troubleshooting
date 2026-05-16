#!/usr/bin/env python3
import json
import re
import shutil
import zipfile
from dataclasses import dataclass
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
EXTRACTED_DIR = ROOT / "source-ppts" / "extracted-text"
EXTRACTED_REFERENCES_DIR = ROOT / "source-ppts" / "extracted-references"
INVENTORY_JSON = EXTRACTED_DIR / "pptx-inventory.json"
REFERENCE_INVENTORY_JSON = EXTRACTED_REFERENCES_DIR / "reference-inventory.json"
OUT_ROOT = ROOT / "machine-troubleshooting-skills"
DIST_DIR = OUT_ROOT / "dist"


REFERENCE_FILE_PATTERNS = [
    ("dishwasher", ["洗碗机故障代码"]),
    ("oven", ["烤箱故障代码", "BO210", "BM450"]),
    ("microwave-oven", ["BM220", "BMP22", "BMP25", "BM450"]),
    ("steam-oven", ["蒸烤箱故障代码"]),
    ("combi-microwave-steam-oven", ["蒸烤箱故障代码", "BMP22", "BMP25", "BM450"]),
    ("warming-drawer", ["AW240190CN"]),
    ("refrigeration-product", ["嵌冰故障代码"]),
    ("standard-refrigerator", ["嵌冰故障代码"]),
    ("built-in-refrigerator", ["嵌冰故障代码"]),
    ("wine-cabinet", ["酒柜故障代码"]),
    ("gas-hob", ["电磁灶故障代码"]),
    ("installation-guide", ["安装操作指南-2026"]),
]


DEVICE_PATTERNS = [
    ("晶御智能咨询", "home-connect-consultation", "晶御智能咨询"),
    ("微蒸烤", "combi-microwave-steam-oven", "微蒸烤三合一"),
    ("微波烤箱", "microwave-oven", "微波烤箱"),
    ("微波炉", "microwave-oven", "微波炉"),
    ("普通冰箱", "standard-refrigerator", "普通冰箱"),
    ("制冷产品", "refrigeration-product", "制冷产品"),
    ("嵌冰", "built-in-refrigerator", "嵌入式冰箱"),
    ("酒柜", "wine-cabinet", "酒柜"),
    ("洗衣机", "washer-dryer", "洗衣机/洗干一体机"),
    ("壁挂式洗衣机", "wall-mounted-washer", "壁挂式洗衣机"),
    ("干衣机", "dryer", "干衣机"),
    ("洗碗机", "dishwasher", "洗碗机"),
    ("烤箱", "oven", "烤箱"),
    ("蒸箱", "steam-oven", "蒸箱"),
    ("抽屉蒸箱", "drawer-steam-oven", "抽屉蒸箱"),
    ("暖碟", "warming-drawer", "暖碟抽屉"),
    ("吸油烟机", "range-hood", "吸油烟机"),
    ("烟机", "range-hood", "烟机"),
    ("燃气灶", "gas-hob", "燃气灶"),
    ("电热水器", "electric-water-heater", "电热水器"),
    ("咖啡机", "coffee-machine", "咖啡机"),
    ("消毒柜", "disinfection-cabinet", "消毒柜"),
    ("吸尘器", "vacuum-cleaner", "吸尘器"),
    ("厨师机", "stand-mixer", "厨师机"),
    ("Cookit", "cookit", "Cookit 智能烹饪机"),
    ("加热破壁机", "heated-blender", "加热破壁机"),
    ("打蛋器", "egg-beater", "打蛋器"),
    ("料理机", "blender", "料理机/手持式搅拌棒"),
    ("嵌饮机", "built-in-beverage-machine", "嵌饮机"),
    ("种植机", "planter", "种植机"),
    ("安装操作指南", "installation-guide", "安装操作指南"),
]


ISSUE_PATTERNS = [
    ("不通电", "no-power", ["不通电", "没电", "无电", "不显示"]),
    ("不工作", "not-working", ["不工作", "不启动", "通电不工作", "无法启动"]),
    ("加热异常", "heating-abnormal", ["加热异常", "不加热", "加热慢", "加热过度", "加热不均"]),
    ("不制冷", "no-cooling", ["不制冷", "制冷差", "冷藏", "冷冻", "保鲜"]),
    ("报警", "alarm", ["报警", "蜂鸣", "提示音"]),
    ("显示异常", "display-error", ["显示异常", "故障代码", "E代码", "E 代码", "异常显示", "显示"]),
    ("声音问题", "noise", ["声音", "噪音", "异响", "振动"]),
    ("门问题", "door-problem", ["门打不开", "门关不上", "门关不严", "门体", "门"]),
    ("按键问题", "button-problem", ["按键", "触摸", "面板"]),
    ("照明灯不亮", "light-not-working", ["照明灯", "灯不亮", "灯"]),
    ("漏水", "water-leak", ["漏水", "积水", "冷凝水"]),
    ("水路/出水问题", "water-output", ["出水", "不出水", "水量", "水压", "进水", "排水"]),
    ("清洁/除垢", "cleaning-descaling", ["清洁", "除垢", "钙化", "油污"]),
    ("配对/连接问题", "pairing-connection", ["配对", "连接", "联网", "无法连接", "wifi", "WiFi", "离线", "掉线"]),
    ("远程控制", "remote-control", ["远程控制", "无法远程"]),
    ("通知问题", "notification", ["通知", "推送"]),
    ("软件升级", "software-upgrade", ["软件", "固件", "升级"]),
    ("APP下载/账号", "app-account", ["APP", "下载", "账号", "注册", "登录"]),
    ("配件/附件", "accessory", ["配件", "附件", "安装到位"]),
    ("圆盘不转", "turntable-not-rotating", ["圆盘不转", "圆盘转不动"]),
    ("烧烤功能异常", "grill-abnormal", ["烧烤", "烤熟", "焦糊"]),
    ("吸力不足", "weak-suction", ["吸力", "吸不干净"]),
    ("种子/植物问题", "plant-growth", ["种子", "发芽", "植物", "枯萎", "绿藻", "生虫"]),
    ("安装操作", "installation-operation", ["安装", "拆卸", "操作指南"]),
]

DEVICE_ISSUE_OVERRIDES = {
    "coffee-machine": [
        ("不通电/无显示", "no-power", ["不通电", "无显示", "No Power"]),
        ("不出咖啡", "no-coffee-output", ["不出咖啡", "No coffee outlet", "没有咖啡出来"]),
        ("检测不到水箱/水", "water-tank-detection", ["检测不到水箱", "检测不到水", "水箱", "Water tank empty"]),
        ("检测不到咖啡豆", "coffee-bean-detection", ["检测不到咖啡豆", "添加咖啡豆", "Coffee fill quantity"]),
        ("不出热水", "no-hot-water", ["不出热水", "No water dispensing"]),
        ("异常显示/灯显", "display-light-error", ["异常显示", "灯显", "英文代码", "指示灯闪烁"]),
        ("清洁", "cleaning", ["清洁", "运行清洁程序", "Service Clean"]),
        ("除垢", "descaling", ["除垢", "除钙", "Service Descale"]),
        ("奶泡问题", "milk-foam", ["奶泡", "奶泡效果不好", "不出奶泡", "牛奶泡沫不足"]),
    ],
    "gas-hob": [
        ("点不着火/点火困难", "no-ignition", ["点不着火", "点火困难", "No ignition", "Ignition problem"]),
        ("保不住火", "flame-goes-out", ["保不住火", "手一松就熄灭"]),
        ("点火时间长", "slow-ignition", ["点火时间长"]),
        ("火焰异常", "flame-abnormal", ["火焰异常"]),
        ("显示异常", "display-error", ["显示异常", "故障代码"]),
        ("按键不灵/锁定", "button-lock", ["按键不灵", "锁定"]),
        ("声音问题", "noise", ["声音问题", "噪音", "异响"]),
        ("烟机联动", "hood-linkage", ["烟机联动", "联动功能", "连接配对"]),
    ],
    "egg-beater": [
        ("不工作/完全不运转", "not-working", ["不工作", "完全不运转", "不运转"]),
        ("工作但不能正常打发", "whipping-abnormal", ["工作但不能正常打发", "不能正常打发", "搅拌"]),
        ("声音问题", "noise", ["声音问题", "声音", "异响"]),
        ("食物加工效果不好", "food-processing-poor", ["食物加工效果不好"]),
        ("退桨键无法弹回/按下", "eject-button-stuck", ["退桨键无法弹回", "退桨键", "按下"]),
        ("异味/焦糊味", "smell-burnt", ["异味", "焦糊味"]),
        ("打发桨碰撞/晃动/变形", "beater-attachment-damaged", ["打发桨", "碰撞", "晃动", "变形"]),
    ],
    "planter": [
        ("种子胶囊问题", "seed-capsule", ["种子胶囊问题", "胶囊贴纸", "收到的种子不符", "发错类型"]),
        ("种子不发芽", "seed-not-germinating", ["种子不发芽", "萌芽期", "18°-25°", "岩棉"]),
        ("植物异常或死亡", "plant-abnormal", ["植物异常", "死亡", "枯萎", "生虫", "绿藻", "倒伏", "灼伤"]),
    ],
}


SKIP_ISSUE_TOKENS = {
    "BSH Home Appliances Group",
    "Internal",
    "修改",
    "版本记录",
    "故障树",
    "相关内容简介",
    "目录",
    "提醒",
    "诊断代码",
}


@dataclass
class Slide:
    num: int
    lines: list[str]


def clean_text(value: str) -> str:
    value = re.sub(r"\s+", " ", value).strip()
    return value.strip(" ：:/|,，。()（）[]【】")


def slugify(value: str) -> str:
    value = value.lower()
    value = re.sub(r"[^a-z0-9]+", "-", value)
    value = re.sub(r"-+", "-", value).strip("-")
    return value or "source"


def detect_device(relative_path: str) -> tuple[str, str]:
    for needle, slug, name in DEVICE_PATTERNS:
        if needle in relative_path:
            return slug, name
    stem = Path(relative_path).stem
    ascii_slug = slugify(stem)
    return ascii_slug, stem


def parse_slides(path: Path) -> list[Slide]:
    slides: list[Slide] = []
    current_num = None
    current_lines: list[str] = []
    for raw in path.read_text(encoding="utf-8").splitlines():
        match = re.match(r"^## Slide (\d+)", raw)
        if match:
            if current_num is not None:
                slides.append(Slide(current_num, current_lines))
            current_num = int(match.group(1))
            current_lines = []
            continue
        if current_num is None:
            continue
        if raw.startswith("- "):
            line = clean_text(raw[2:])
            if line and line != "[no text extracted]":
                current_lines.append(line)
    if current_num is not None:
        slides.append(Slide(current_num, current_lines))
    return slides


def compact_lines(lines: list[str]) -> list[str]:
    compacted: list[str] = []
    for line in lines:
        if line in {"/", "-", "—"}:
            continue
        if len(line) == 1 and re.match(r"[A-Za-z0-9]", line):
            continue
        if line and line not in compacted:
            compacted.append(line)
    return compacted


def build_issue(title: str, slug: str, keywords: list[str], source: str = "generic") -> dict:
    return {"title": title, "slug": slug, "keywords": keywords, "source": source}


def detect_issues(slides: list[Slide], device_slug: str, device_name: str) -> list[dict]:
    if device_slug in DEVICE_ISSUE_OVERRIDES:
        joined_all = "\n".join("\n".join(slide.lines) for slide in slides)
        issues = [
            build_issue(title, slug, keywords, "override")
            for title, slug, keywords in DEVICE_ISSUE_OVERRIDES[device_slug]
            if any(keyword in joined_all for keyword in keywords)
        ]
        if issues:
            return issues

    source_lines = compact_lines(slides[0].lines[:60] if slides else [])
    candidates: list[tuple[str, str, list[str]]] = []

    joined_all = "\n".join("\n".join(slide.lines) for slide in slides)
    allowed_slugs = None
    if "晶御" in device_name or "咨询" in device_name:
        allowed_slugs = {
            "pairing-connection",
            "remote-control",
            "notification",
            "software-upgrade",
            "app-account",
            "display-error",
            "installation-operation",
        }
    elif "指南" in device_name:
        allowed_slugs = {"installation-operation", "consultation-guide"}
    if "晶御" in device_name or "咨询" in device_name or "指南" in device_name:
        detection_text = joined_all
    else:
        detection_text = "\n".join("\n".join(slide.lines) for slide in slides[:2])
    for title, slug, keywords in ISSUE_PATTERNS:
        if allowed_slugs is not None and slug not in allowed_slugs:
            continue
        if slug == "grill-abnormal" and not any(marker in device_slug for marker in ["microwave", "oven"]):
            continue
        if slug == "pairing-connection" and not any(
            marker in joined_all for marker in ["晶御", "Home Connect", "HomeConnect", "联网", "配对", "wifi", "WiFi", "离线", "掉线", "小程序"]
        ):
            continue
        if any(keyword in detection_text for keyword in keywords):
            candidates.append((title, slug, keywords))

    for line in source_lines:
        if line in SKIP_ISSUE_TOKENS:
            continue
        if len(line) > 18:
            continue
        if any(token in line for token in ["故障树", "BSH", "Internal"]):
            continue
        for title, slug, keywords in ISSUE_PATTERNS:
            if slug == "grill-abnormal" and not any(marker in device_slug for marker in ["microwave", "oven"]):
                continue
            if any(keyword in line for keyword in keywords):
                candidates.append((title, slug, keywords + [line]))
                break

    if not candidates:
        if "咨询" in device_name or "指南" in device_name:
            candidates.append(("咨询/指南入口", "consultation-guide", ["咨询", "指南", "流程"]))
        else:
            candidates.append(("通用故障入口", "general-troubleshooting", ["故障", device_name]))

    deduped = []
    seen = set()
    for title, slug, keywords in candidates:
        if slug in seen:
            continue
        seen.add(slug)
        deduped.append(build_issue(title, slug, keywords))
    return deduped


def has_source_signal(slides: list[Slide], issue: dict) -> bool:
    if issue.get("source") == "override":
        return True
    relevant = find_relevant_slides(slides, issue)
    actions = detect_actions(relevant)
    return bool(extract_dc_codes(relevant) or extract_decision_nodes(relevant) or any(actions.values()))


def find_relevant_slides(slides: list[Slide], issue: dict) -> list[Slide]:
    scored = []
    for slide in slides:
        text = "\n".join(slide.lines)
        score = sum(1 for keyword in issue["keywords"] if keyword and keyword in text)
        if issue["title"] in text:
            score += 2
        if score:
            scored.append((score, slide.num, slide))
    if not scored:
        return slides[:2]
    scored.sort(key=lambda item: (-item[0], item[1]))
    return [item[2] for item in scored[:4]]


def extract_dc_codes(slides: list[Slide]) -> list[str]:
    text = " ".join(line for slide in slides for line in slide.lines)
    codes = set()
    for match in re.finditer(r"(?<![A-Za-z0-9])(?=[A-Z0-9]{10,14}(?![A-Za-z0-9]))(?=[A-Z0-9]*\d)[A-Z0-9]{10,14}(?![A-Za-z0-9])", text):
        codes.add(re.sub(r"\s+", "", match.group(0)))
    return sorted(codes)


def is_code_like(line: str) -> bool:
    return bool(re.fullmatch(r"(?=[A-Z0-9]{8,14})(?=[A-Z0-9]*\d)[A-Z0-9]{8,14}", line))


def detect_actions(slides: list[Slide]) -> dict:
    text = "\n".join(line for slide in slides for line in slide.lines)
    return {
        "has_acc": "ACC" in text or "接受解释" in text or "电话解决" in text,
        "has_dispatch": "派工" in text or "安排技术人员上门" in text or "上门检查" in text,
        "has_transfer": "转人工" in text or "转接" in text or "专线" in text,
        "has_video": "视频" in text,
        "has_user_acceptance": "接受" in text or "不接受" in text,
    }


def excerpt(slides: list[Slide], max_lines: int = 70) -> str:
    lines = []
    for slide in slides:
        lines.append(f"### Slide {slide.num}")
        for line in slide.lines[:24]:
            lines.append(f"- {line}")
        lines.append("")
        if len(lines) >= max_lines:
            break
    return "\n".join(lines[:max_lines]).rstrip()


def yaml_list(values: list[str]) -> str:
    if not values:
        return "[]"
    return "[" + ", ".join(json.dumps(value, ensure_ascii=False) for value in values) + "]"


def yaml_string(value: str) -> str:
    return json.dumps(value, ensure_ascii=False)


def load_reference_inventory() -> dict[str, dict]:
    if not REFERENCE_INVENTORY_JSON.exists():
        return {}
    items = json.loads(REFERENCE_INVENTORY_JSON.read_text(encoding="utf-8"))
    return {item["relative_path"]: item for item in items}


def reference_files_for(device_slug: str, device_name: str, reference_inventory: dict[str, dict]) -> list[dict]:
    files = list(reference_inventory.values())
    for slug, needles in REFERENCE_FILE_PATTERNS:
        if slug != device_slug:
            continue
        matches = []
        for item in files:
            name = Path(item["relative_path"]).name
            if any(needle in name for needle in needles):
                matches.append(item)
        break
    else:
        matches = []
    if "冰箱" in device_name:
        for item in files:
            if "嵌冰故障代码" in Path(item["relative_path"]).name and item not in matches:
                matches.append(item)
    entries = []
    for item in sorted(matches, key=lambda value: value["relative_path"]):
        rel = item["relative_path"]
        entries.append(
            {
                "path": ROOT / rel,
                "relative_path": rel,
                "file_type": item.get("file_type", Path(rel).suffix.lower().lstrip(".")),
                "parse_status": item.get("parse_status", "linked_not_parsed"),
                "extracted_text": item.get("extracted_text"),
            }
        )
    return entries


def extract_decision_nodes(slides: list[Slide], max_nodes: int = 12) -> list[dict]:
    question_markers = ["请问", "是否", "有没有", "吗", "？", "看一下", "确认"]
    action_markers = ["建议", "请您", "安排", "联系", "观察", "跳转", "生成", "登记", "派工", "寄修", "转"]
    nodes: list[dict] = []
    seen: set[tuple[str, str]] = set()

    for slide in slides:
        lines = compact_lines(slide.lines)
        for index, line in enumerate(lines):
            if len(nodes) >= max_nodes:
                break
            node_type = None
            if any(marker in line for marker in question_markers):
                node_type = "ask"
            elif any(marker in line for marker in action_markers):
                node_type = "action"
            elif 1 < len(line) <= 18 and not is_code_like(line) and index > 0 and index < len(lines) - 1:
                previous_line = lines[index - 1]
                next_line = lines[index + 1]
                if any(marker in previous_line for marker in question_markers) or any(marker in next_line for marker in action_markers):
                    node_type = "branch"
            if not node_type:
                continue
            key = (node_type, line)
            if key in seen:
                continue
            seen.add(key)
            nodes.append(
                {
                    "node_id": f"n{len(nodes) + 1:03d}",
                    "type": node_type,
                    "source_slide": f"Slide {slide.num}",
                    "text": line,
                    "needs_source_confirmation": True,
                }
            )
        if len(nodes) >= max_nodes:
            break
    return nodes


def decision_nodes_yaml(nodes: list[dict]) -> str:
    if not nodes:
        return "[]"
    lines = []
    for node in nodes:
        lines.append(f"- node_id: {node['node_id']}")
        lines.append(f"  type: {node['type']}")
        lines.append(f"  source_slide: {yaml_string(node['source_slide'])}")
        lines.append(f"  text: {yaml_string(node['text'])}")
        lines.append("  needs_source_confirmation: true")
    return "\n".join(lines)


def reference_files_yaml(reference_files: list[dict]) -> str:
    if not reference_files:
        return "[]"
    lines = []
    for item in reference_files:
        lines.append(f"- path: {yaml_string(item['relative_path'])}")
        lines.append(f"  file_type: {yaml_string(item['file_type'])}")
        lines.append(f"  parse_status: {yaml_string(item['parse_status'])}")
        if item.get("extracted_text"):
            lines.append(f"  extracted_text: {yaml_string(item['extracted_text'])}")
    return "\n".join(lines)


def write_child_skill(pack_dir: Path, batch_name: str, item: dict, device_slug: str, device_name: str, issue: dict, slides: list[Slide], reference_files: list[dict]):
    relevant = find_relevant_slides(slides, issue)
    codes = extract_dc_codes(relevant)
    actions = detect_actions(relevant)
    decision_nodes = extract_decision_nodes(relevant)
    skill_name = f"{device_slug}-{issue['slug']}"
    path = pack_dir / "skills" / f"{skill_name}.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    source_rel = Path(item["extracted_text"]).relative_to(ROOT)

    suggested_action = "unknown"
    if actions["has_dispatch"]:
        suggested_action = "dispatch"
    elif actions["has_transfer"]:
        suggested_action = "transfer"
    elif actions["has_acc"]:
        suggested_action = "acc"

    content = f"""---
name: {skill_name}
description: Use when diagnosing or routing {device_name} - {issue['title']} from the enterprise troubleshooting source flow.
entry_keywords: {yaml_list([device_name, issue['title']] + issue['keywords'][:6])}
---

# {device_name} - {issue['title']}

## Source Scope

```yaml
source_batch: {batch_name}
source_file: {item['relative_path']}
extracted_text: {source_rel}
source_slides: {yaml_list([f"Slide {slide.num}" for slide in relevant])}
conversion_status: partial
needs_source_confirmation: true
```

## Applicability

- Applies when the user describes `{device_name}` with symptoms matching `{issue['title']}` or these source keywords: {", ".join(issue['keywords'][:8])}.
- Does not apply when the device type or issue clearly belongs to another device router.

## User Information To Collect

- 设备型号或系列。
- 用户原始故障描述。
- 是否有显示、报警、图标、灯闪烁或错误代码。
- 是否已尝试过源流程要求的低风险外部检查。
- 用户是否接受解释、观察、在线支持、转接或派工。

## Source-Derived Markers

```yaml
dc_codes: {yaml_list(codes)}
action_markers:
  acc_or_phone_resolution: {str(actions['has_acc']).lower()}
  dispatch_or_onsite: {str(actions['has_dispatch']).lower()}
  transfer_or_specialist: {str(actions['has_transfer']).lower()}
  video_required_or_mentioned: {str(actions['has_video']).lower()}
  user_acceptance_branch: {str(actions['has_user_acceptance']).lower()}
```

## Reference Files

```yaml
reference_files:
{reference_files_yaml(reference_files) if reference_files else "  []"}
```

Reference files are linked for traceability. XLSX files and many PDFs have extracted Markdown under `source-ppts/extracted-references/`; PNG files may be metadata-only. Code meanings still require business validation before production use.

## Source-Derived Decision Nodes

```yaml
decision_nodes:
{decision_nodes_yaml(decision_nodes) if decision_nodes else "  []"}
```

## Execution Flow

```mermaid
flowchart TD
  A["用户描述 {device_name} 问题"] --> B["路由命中：{issue['title']}"]
  B --> C["一次只确认一个源流程问题"]
  C --> D{{"是否出现错误代码/报警/图标/灯显？"}}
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
  target_skill: {skill_name}
  device_type: {device_name}
  issue_type: {issue['title']}
  dc_code: null
  action_type: {suggested_action}
  video_required: {str(actions['has_video']).lower()}
  variables: {{}}
  needs_source_confirmation: true
```

## Source Excerpt

{excerpt(relevant)}
"""
    path.write_text(content, encoding="utf-8")
    return {
        "title": issue["title"],
        "slug": issue["slug"],
        "skill_name": skill_name,
        "path": path,
        "slides": [slide.num for slide in relevant],
        "codes": codes,
        "actions": actions,
        "decision_nodes": decision_nodes,
    }


def write_device_pack(batch_dir: Path, batch_name: str, item: dict, used_slugs: set[str], reference_inventory: dict[str, dict]) -> dict:
    extracted_path = Path(item["extracted_text"])
    slides = parse_slides(extracted_path)
    device_slug, device_name = detect_device(item["relative_path"])
    if device_slug in used_slugs:
        source_suffix = slugify(Path(item["relative_path"]).stem)[:48]
        device_slug = f"{device_slug}-{source_suffix}"
    used_slugs.add(device_slug)
    device_dir = batch_dir / f"{device_slug}-skill-pack-v1"
    if device_dir.exists():
        shutil.rmtree(device_dir)
    device_dir.mkdir(parents=True, exist_ok=True)
    issues = [issue for issue in detect_issues(slides, device_slug, device_name) if has_source_signal(slides, issue)]
    if not issues:
        issues = [build_issue("通用故障入口", "general-troubleshooting", ["故障", device_name], "fallback")]
    reference_files = reference_files_for(device_slug, device_name, reference_inventory)
    child_results = [
        write_child_skill(device_dir, batch_name, item, device_slug, device_name, issue, slides, reference_files)
        for issue in issues
    ]

    issue_rows = "\n".join(
        f"| {result['title']} | `{result['skill_name']}` | partial | Slide {', '.join(map(str, result['slides']))} | {', '.join(result['codes']) or '未抽取到'} |"
        for result in child_results
    )
    (device_dir / "coverage-map.md").write_text(
        f"""# {device_name} Coverage Map

| Source Entry | Skill | Status | Source Slides | DC Codes |
| --- | --- | --- | --- | --- |
{issue_rows}

## Status Meaning

`partial` means the source PPT text has been converted into a callable Skill draft, but branch geometry and visual connectors still need PPT visual validation before marking it `converted`.
""",
        encoding="utf-8",
    )

    router_rows = "\n".join(
        f"| {result['title']} | {', '.join(issues[index]['keywords'][:6])} | `{result['skill_name']}` |"
        for index, result in enumerate(child_results)
    )
    (device_dir / "device-router.md").write_text(
        f"""---
name: {device_slug}-router
description: Route {device_name} user faults to source-derived child skills.
---

# {device_name} Device Router

## Source

```yaml
source_batch: {batch_name}
source_file: {item['relative_path']}
extracted_text: {Path(item['extracted_text']).relative_to(ROOT)}
conversion_status: partial
```

## Routing Table

| User Signal | Source Keywords | Target Skill |
| --- | --- | --- |
{router_rows}

## Fallback

If multiple symptoms are present, first collect the device model, visible error code, power/display state, and the user's highest-priority symptom. If the route is still ambiguous, set `needs_manual_triage: true`.
""",
        encoding="utf-8",
    )

    (device_dir / "README.md").write_text(
        f"""# {device_name} Skill Pack v1

This pack converts `{item['relative_path']}` into Markdown skills for Agent/Codex troubleshooting execution.

## Files

- `device-router.md`: routes user symptoms to child skills.
- `skills/*.md`: source-derived child troubleshooting skills.
- `coverage-map.md`: source entries and conversion status.
- `source-extract.md`: pointer and selected source text.
- `reference-files.md`: linked PDF/XLSX/PNG source references when available.

## Conversion Boundary

This is a first-pass text conversion from extracted PPT content. Branch connectors, embedded images, external Excel/PDF lookup tables, and model-specific operations require visual/source validation before production use.
""",
        encoding="utf-8",
    )

    if reference_files:
        ref_lines = ["# Reference Files", ""]
        ref_lines.append("These files are linked for traceability. Basic PDF text and XLSX worksheet rows are extracted when available, but they are not business-validated structured code tables in this generated pass.")
        ref_lines.append("")
        ref_lines.append("| File | Type | Parse Status |")
        ref_lines.append("| --- | --- | --- |")
        for ref_item in reference_files:
            extracted = f"<br>`{ref_item['extracted_text']}`" if ref_item.get("extracted_text") else ""
            ref_lines.append(f"| `{ref_item['relative_path']}`{extracted} | `{ref_item['file_type']}` | `{ref_item['parse_status']}` |")
        ref_lines.append("")
        (device_dir / "reference-files.md").write_text("\n".join(ref_lines), encoding="utf-8")

    selected = []
    for slide in slides[:8]:
        selected.append(f"## Slide {slide.num}")
        selected.extend(f"- {line}" for line in slide.lines[:30])
        selected.append("")
    (device_dir / "source-extract.md").write_text(
        f"""# Source Extract

- Source PPT: `{item['relative_path']}`
- Extracted text: `{Path(item['extracted_text']).relative_to(ROOT)}`
- Slides: {item['slides']}
- Text items: {item['text_items']}

{chr(10).join(selected).rstrip()}
""",
        encoding="utf-8",
    )

    return {
        "device_slug": device_slug,
        "device_name": device_name,
        "device_dir": device_dir,
        "source": item["relative_path"],
        "issues": child_results,
    }


def batch_name_for_index(index: int) -> str:
    return f"batch-{3 + (index - 1) // 5:02d}"


def clean_generated_batch(batch_dir: Path):
    marker = batch_dir / ".generated-by"
    if batch_dir.exists():
        if not marker.exists():
            raise RuntimeError(f"Refusing to overwrite non-generated batch: {batch_dir}")
        shutil.rmtree(batch_dir)
    batch_dir.mkdir(parents=True)
    marker.write_text("scripts/generate_skill_packs.py\n", encoding="utf-8")


def write_batch(batch_name: str, items: list[dict], reference_inventory: dict[str, dict]) -> dict:
    batch_dir = OUT_ROOT / batch_name
    clean_generated_batch(batch_dir)
    used_slugs: set[str] = set()
    results = [write_device_pack(batch_dir, batch_name, item, used_slugs, reference_inventory) for item in items]

    device_rows = "\n".join(
        f"| {result['device_name']} | `{result['device_dir'].name}/device-router.md` | {len(result['issues'])} | `{result['source']}` |"
        for result in results
    )
    (batch_dir / "README.md").write_text(
        f"""# {batch_name} Machine Troubleshooting Skill Packs

This batch was generated from source PPT extracted text.

| Device / Business | Router | Child Skills | Source PPT |
| --- | --- | ---: | --- |
{device_rows}

## Production Boundary

All device packs in this batch are marked `partial` and `needs_source_confirmation: true` until the original PPT visual flow connectors and external lookup files are validated.
""",
        encoding="utf-8",
    )

    router_rows = "\n".join(
        f"| {result['device_name']} | `{result['device_slug']}` | `{result['device_dir'].name}/device-router.md` |"
        for result in results
    )
    (batch_dir / "global-router.md").write_text(
        f"""# {batch_name} Global Router

| Device Signal | Device Slug | Router |
| --- | --- | --- |
{router_rows}

Route first by device/business name, then by the target device router.
""",
        encoding="utf-8",
    )

    coverage_rows = []
    for result in results:
        for issue in result["issues"]:
            coverage_rows.append(
                f"| {result['device_name']} | {issue['title']} | `{issue['skill_name']}` | partial | `{result['source']}` |"
            )
    (batch_dir / "batch-coverage-map.md").write_text(
        "# Batch Coverage Map\n\n| Device | Entry | Skill | Status | Source |\n| --- | --- | --- | --- | --- |\n"
        + "\n".join(coverage_rows)
        + "\n",
        encoding="utf-8",
    )

    (batch_dir / "global-data-contract.md").write_text(
        """# Global Data Contract

Every generated child skill emits:

```yaml
target_skill: string
device_type: string
issue_type: string
dc_code: string | null
action_type: self_help | acc | dispatch | close | transfer | unknown
video_required: boolean
variables: object
needs_source_confirmation: boolean
```

`needs_source_confirmation` remains `true` for this generated pass because PPT connector geometry has not been visually validated.
""",
        encoding="utf-8",
    )

    (batch_dir / "codex-batch-instruction.md").write_text(
        f"""# Codex Batch Instruction

Use this batch when routing source-derived machine troubleshooting flows.

1. Read `{batch_name}/global-router.md`.
2. Enter the matching device pack's `device-router.md`.
3. Use exactly one child skill at a time.
4. Ask one diagnostic question at a time.
5. Preserve DC/ACC/dispatch/transfer/video markers from the child skill.
6. Do not invent missing source rules; keep `needs_source_confirmation: true` when unclear.
7. Escalate to manual triage when the user's symptom spans multiple devices or conflicting flows.
""",
        encoding="utf-8",
    )

    return {"batch": batch_name, "dir": batch_dir, "devices": results}


def zip_dir(source_dir: Path, zip_path: Path):
    if zip_path.exists():
        zip_path.unlink()
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for path in sorted(source_dir.rglob("*")):
            if path.is_file():
                archive.write(path, path.relative_to(source_dir.parent))


def main():
    if not INVENTORY_JSON.exists():
        raise SystemExit(
            "source-ppts/extracted-text/pptx-inventory.json is not present. "
            "This repository intentionally excludes source extraction intermediates; "
            "restore them locally before regenerating skill packs."
        )
    inventory = json.loads(INVENTORY_JSON.read_text(encoding="utf-8"))
    reference_inventory = load_reference_inventory()
    for item in inventory:
        item["extracted_text"] = str((EXTRACTED_DIR / item["extracted_text"]).resolve())

    grouped: dict[str, list[dict]] = {}
    for index, item in enumerate(inventory, start=1):
        grouped.setdefault(batch_name_for_index(index), []).append(item)

    DIST_DIR.mkdir(parents=True, exist_ok=True)
    batch_results = [write_batch(batch, items, reference_inventory) for batch, items in sorted(grouped.items())]
    for result in batch_results:
        zip_dir(result["dir"], DIST_DIR / f"{result['batch']}.zip")

    all_zip = DIST_DIR / "machine-troubleshooting-generated-batches-03-09.zip"
    if all_zip.exists():
        all_zip.unlink()
    with zipfile.ZipFile(all_zip, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for result in batch_results:
            for path in sorted(result["dir"].rglob("*")):
                if path.is_file():
                    archive.write(path, path.relative_to(OUT_ROOT.parent))

    summary_rows = []
    total_skills = 0
    for result in batch_results:
        child_count = sum(len(device["issues"]) for device in result["devices"])
        total_skills += child_count
        summary_rows.append(
            f"| `{result['batch']}` | {len(result['devices'])} | {child_count} | `dist/{result['batch']}.zip` |"
        )
    (OUT_ROOT / "generated-batches-index.md").write_text(
        f"""# Generated Batches Index

Generated by `scripts/generate_skill_packs.py` from `source-ppts/extracted-text/pptx-inventory.json`.

| Batch | Device Packs | Child Skills | ZIP |
| --- | ---: | ---: | --- |
{chr(10).join(summary_rows)}

## Aggregate

- Source PPT files: {len(inventory)}
- Generated batches: {len(batch_results)}
- Generated child skills: {total_skills}
- Full ZIP: `dist/{all_zip.name}`

## Boundary

These are full-source first-pass generated packs. They preserve source text markers and normalized execution fields, but remain `partial` until visual flow validation is performed against the original PPTs and reference PDFs/XLSX files.
""",
        encoding="utf-8",
    )
    print(f"generated {len(batch_results)} batches, {len(inventory)} device packs, {total_skills} child skills")


if __name__ == "__main__":
    main()
