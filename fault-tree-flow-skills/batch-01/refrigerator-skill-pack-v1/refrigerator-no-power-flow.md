---
name: refrigerator-no-power-flow
device_type: 冰箱
issue_type: 不通电
source_batch: batch-01
source_file: source-ppts/raw/zip-new-folder/新建文件夹/1.普通冰箱故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "冰箱"
  - "不通电"
  - "没电"
  - "不工作"
---

# 冰箱 - 不通电

## Trigger Keywords

- 冰箱
- 不通电
- 没电
- 不工作

## Flow

```mermaid
flowchart TD
  start["不通电"]
  n001{"先确认连接冰箱的电源插座是否有电"}
  n002["插座无电：建议检查配电箱空开或联系物业上门检查"]
  n003{"插座有电：区分电脑温控和机械温控"}
  n004{"电脑温控：确认是否存在单独电源开关以及是否打开"}
  n005{"机械温控：确认当前档位是否为 `0`"}
  n006["源 PPT 同时出现 ACC、派工、用户接受/不接受、视频无需节点；精确分支连接需视觉复核"]
  r001["结果：unknown"]
  start --> n001
  n001 --> n002
  n002 --> n003
  n003 --> n004
  n004 --> n005
  n005 --> n006
  n006 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | unknown | 111100000000, 11A200000000 | false |

## Source Trace

- Source slide: Slide 2
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_1.普通冰箱故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-01/refrigerator-skill-pack-v1/skills/refrigerator-no-power.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
