---
name: dishwasher-heating-abnormal-flow
device_type: 洗碗机
issue_type: 加热异常
source_batch: batch-03
source_file: zip-1/1/GGN_洗碗机产品故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "洗碗机"
  - "加热异常"
  - "不加热"
  - "加热慢"
  - "加热过度"
  - "加热不均"
---

# 洗碗机 - 加热异常

## Trigger Keywords

- 洗碗机
- 加热异常
- 不加热
- 加热慢
- 加热过度
- 加热不均

## Flow

```mermaid
flowchart TD
  start["加热异常"]
  n001{"检查光亮剂是否足够"}
  n002{"或光亮剂是否消耗完毕"}
  n003{"是餐具有水还是内腔侧壁或者碗篮上有水？"}
  n004{"碗篮有水"}
  n005{"餐具是洗完当天就取出的还是第二天拿出来的？"}
  n006{"侧壁有水"}
  n007{"洗涤程序结束后打开门，碗碟是热的吗？"}
  n008{"显示什么样的图标或代码？"}
  n009["派工"]
  n010["跳转到“显示"]
  n011{"提醒：也可以通过型号在对比工具查询机器是否带有相关附加功能"}
  n012["适当增加光亮剂投放量，观察使用"]
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 --> n003
  n003 --> n004
  n004 -->|碗篮有水| n005
  n005 --> n006
  n006 -->|侧壁有水| n007
  n007 --> n008
  n008 --> n009
  n009 --> n010
  n010 --> n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | A11000000000, A110S1000000, A110S2000000, A23100000000, A233C4000000 | false |

## Source Trace

- Source slide: Slide 2, Slide 7, Slide 15
- Original extracted text: `source-ppts/extracted-text/zip-1_1_GGN_洗碗机产品故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-03/dishwasher-skill-pack-v1/skills/dishwasher-heating-abnormal.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
