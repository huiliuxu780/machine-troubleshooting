---
name: electric-water-heater-noise-flow
device_type: 电热水器
issue_type: 声音问题
source_batch: batch-09
source_file: zip-new-folder/新建文件夹/电热水器_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "电热水器"
  - "声音问题"
  - "声音"
  - "噪音"
  - "异响"
  - "振动"
---

# 电热水器 - 声音问题

## Trigger Keywords

- 电热水器
- 声音问题
- 声音
- 噪音
- 异响
- 振动

## Flow

```mermaid
flowchart TD
  start["声音问题"]
  n001{"是什么样的声音？"}
  n002["当电热水器内部压力过大时，会通过泄压阀泄压，泄压时，水流通过狭小的区域，会产生类似吹哨或啸叫声的声音，这是正常的现象，放心使用"]
  n003{"咕嚕咕嚕（类似水烧开的声音"}
  n004["自来水中含有一定量的空气，当机器加热时，水中的空气会释放出来，产成这种声音，这是正常的现象，放心使用"]
  n005{"近期有没有进行过排污操作？"}
  n006{"有进行过排污操作"}
  n007{"没有进行过排污操作"}
  n008["加热管表面有水垢或内胆有水垢沉淀加热时声音会增大，建议将机器先进行排污再注满水后观察"]
  n009{"电热水器显示屏或指示灯有什么异常显示吗？"}
  n010{"没有异常显示"}
  n011{"有异常显示"}
  n012["跳转“"]
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 --> n003
  n003 -->|咕嚕咕嚕（类似水烧开的声音| n004
  n004 --> n005
  n005 --> n006
  n006 -->|有进行过排污操作| n007
  n007 -->|没有进行过排污操作| n008
  n008 --> n009
  n009 --> n010
  n010 -->|没有异常显示| n011
  n011 -->|有异常显示| n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 140000000000, A11000000000 | false |

## Source Trace

- Source slide: Slide 12, Slide 2, Slide 3, Slide 4
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_电热水器_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-09/electric-water-heater-skill-pack-v1/skills/electric-water-heater-noise.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
