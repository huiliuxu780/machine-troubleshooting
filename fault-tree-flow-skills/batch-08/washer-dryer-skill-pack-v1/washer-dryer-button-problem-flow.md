---
name: washer-dryer-button-problem-flow
device_type: 洗衣机/洗干一体机
issue_type: 按键问题
source_batch: batch-08
source_file: zip-new-folder/新建文件夹/壁挂式洗衣机故障树_V1.0.pptx
needs_source_confirmation: true
entry_keywords:
  - "洗衣机/洗干一体机"
  - "按键问题"
  - "按键"
  - "触摸"
  - "面板"
---

# 洗衣机/洗干一体机 - 按键问题

## Trigger Keywords

- 洗衣机/洗干一体机
- 按键问题
- 按键
- 触摸
- 面板

## Flow

```mermaid
flowchart TD
  start["按键问题"]
  n001{"所有按键都没反应还是个别按键？"}
  n002{"所有按键无反应"}
  n003["可能是按键表面有水渍，先用干抹布擦一擦，单指操作，尽量避免其它手指或手掌靠近触摸屏，长按开始按键，听到门锁上锁后再松手（如图示"]
  n004{"可能是开启了童锁功能，解除童锁就能正常操作了，显示屏上有钥匙符号吗？"}
  n005["提供机器型号，我可以在线指导解锁。也可以参考说明书进行解锁"]
  n006{"没有钥匙符号"}
  n007["安排工程师上门检查"]
  n008{"损坏"}
  n009["安排工程师上门维修"]
  n010{"有什么代码显示或有什么灯在闪烁？"}
  n011["这是儿童锁功能被开启了，提供机器型号，我指导取消就可以了"]
  n012{"黑屏"}
  r001["结果：dispatch"]
  start --> n001
  n001 --> n002
  n002 -->|所有按键无反应| n003
  n003 --> n004
  n004 --> n005
  n005 --> n006
  n006 -->|没有钥匙符号| n007
  n007 --> n008
  n008 -->|损坏| n009
  n009 --> n010
  n010 --> n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | 111100000000, 11A200000000, 130000000000, 1500H8000000, 160100X13000, 17E000000000, 17E000000Y31, 17F000000000 | true |

## Source Trace

- Source slide: Slide 18, Slide 12, Slide 1, Slide 3
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_壁挂式洗衣机故障树_V1.0.md`
- Original generated skill: `machine-troubleshooting-skills/batch-08/washer-dryer-skill-pack-v1/skills/washer-dryer-button-problem.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
