---
name: dishwasher-display-error-flow
device_type: 洗碗机
issue_type: 显示异常
source_batch: batch-05
source_file: zip-new-folder/新建文件夹/11-洗碗机故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "洗碗机"
  - "显示异常"
  - "故障代码"
  - "E代码"
  - "E 代码"
  - "异常显示"
  - "显示"
---

# 洗碗机 - 显示异常

## Trigger Keywords

- 洗碗机
- 显示异常
- 故障代码
- E代码
- E 代码
- 异常显示
- 显示

## Flow

```mermaid
flowchart TD
  start["显示异常"]
  n001{"出现"}
  n002["再联系"]
  n003["安排"]
  n004{"显示什么样的图标或代码？"}
  n005{"这是洗碗盐指示，表示需要添加洗碗盐了"}
  n006{"的洗碗机"}
  n007{"是显示屏显示还是只有灯进行显示的机器呢？"}
  n008{"洗碗盐指示灯"}
  n009{"除了水龙头图标外，是否还有其它故障代码显示？如字母"}
  n010{"多少"}
  n011{"看一下水龙头是不是没有打开？"}
  n012["水龙头顺时针旋转是关闭，逆时针旋转是打开"]
  r001["结果：dispatch"]
  start --> n001
  n001 -->|出现| n002
  n002 --> n003
  n003 --> n004
  n004 --> n005
  n005 -->|这是洗碗盐指示，表示需要添加洗碗盐了| n006
  n006 --> n007
  n007 --> n008
  n008 -->|洗碗盐指示灯| n009
  n009 --> n010
  n010 -->|多少| n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 11A200000000, 130000000000, 130700000000, 160100XH1000, 17E000000000, 17E00000000H, 17E000000999, 17E000000AI1, 17E000000Y07, 17E000000Y26, 17E000000Y27, 17E000000Y28, 17E000000Y42, 17E000000Y75, 17E000000Y83, 17E000000Z32, 6902R3000000, 6902Y5000000, 693000000000, 69C100000000, A11000000000, A18000000000, A1802E000000, A180X2000000, A180X3000000, A180X4000000, A23100000000, A233C4000000 | false |

## Source Trace

- Source slide: Slide 5, Slide 4, Slide 7, Slide 13
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_11-洗碗机故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-05/dishwasher-skill-pack-v1/skills/dishwasher-display-error.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
