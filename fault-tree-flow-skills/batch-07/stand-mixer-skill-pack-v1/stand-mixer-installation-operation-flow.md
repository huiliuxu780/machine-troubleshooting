---
name: stand-mixer-installation-operation-flow
device_type: 厨师机
issue_type: 安装操作
source_batch: batch-07
source_file: zip-new-folder/新建文件夹/厨师机_V_1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "厨师机"
  - "安装操作"
  - "安装"
  - "拆卸"
  - "操作指南"
---

# 厨师机 - 安装操作

## Trigger Keywords

- 厨师机
- 安装操作
- 安装
- 拆卸
- 操作指南

## Flow

```mermaid
flowchart TD
  start["安装操作"]
  n001{"高速接口"}
  n002["旋转臂按钮弹起"]
  n003["旋转臂按钮未弹起"]
  n004{"看一下旋转臂旁边的方形按钮是否已经弹起？"}
  n005{"使用的是高速接口、中、速接口还是低速接口？"}
  n006{"检查接口处的部件是否安装到位？（如搅拌碗、打发桨、搅拌杯、切丝附件等"}
  n007{"将中"}
  n008{"好，机器才能正常工作"}
  n009["建议将附件重新安装，如不能使用，联系"]
  n010["将旋转臂调整至正确的位置，确保方形按钮弹起，再观察使用"]
  n011["来为安排服务"]
  n012["跳转至“"]
  r001["结果：unknown"]
  start --> n001
  n001 -->|高速接口| n002
  n002 --> n003
  n003 --> n004
  n004 --> n005
  n005 --> n006
  n006 --> n007
  n007 -->|将中| n008
  n008 -->|好，机器才能正常工作| n009
  n009 --> n010
  n010 --> n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | unknown | 111100000000, 148100000000, MUMX50GXCN | false |

## Source Trace

- Source slide: Slide 2, Slide 4, Slide 6, Slide 8
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_厨师机_V_1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-07/stand-mixer-skill-pack-v1/skills/stand-mixer-installation-operation.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
