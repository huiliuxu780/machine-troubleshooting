---
name: washer-dryer-water-leak-flow
device_type: 洗衣机/洗干一体机
issue_type: 漏水
source_batch: batch-06
source_file: zip-new-folder/新建文件夹/5.洗衣机、洗干一体机故障树_V1.01.pptx
needs_source_confirmation: true
entry_keywords:
  - "洗衣机/洗干一体机"
  - "漏水"
  - "积水"
  - "冷凝水"
---

# 洗衣机/洗干一体机 - 漏水

## Trigger Keywords

- 洗衣机/洗干一体机
- 漏水
- 积水
- 冷凝水

## Flow

```mermaid
flowchart TD
  start["漏水"]
  n001{"烘干问题:不烘干/程序不运行"}
  n002["不工作：通电筒不转"]
  n003{"不密封"}
  n004{"漏水后地面可能湿滑，注意安全，防止滑倒。看看是哪个位置漏水？水龙头处，料盒处、门圈处还是底部？"}
  n005{"龙头处漏水"}
  n006{"打开机门检查密封圈（橡胶圈）是否损坏？"}
  n007{"看一下地漏处是否有水？"}
  n008{"料盒处漏水"}
  n009["暂时不要使用机器，关闭水龙头（或进水阀门）会安排工程师上门检查"]
  n010{"原因"}
  n011["可能是放入过量的洗衣液或者使用了高泡洗衣液，建议用单脱水将水排掉，单脱水程序结束后，再运行一次"]
  n012{"90"}
  r001["结果：dispatch"]
  start --> n001
  n001 -->|烘干问题:不烘干/程序不运行| n002
  n002 --> n003
  n003 -->|不密封| n004
  n004 --> n005
  n005 -->|龙头处漏水| n006
  n006 --> n007
  n007 --> n008
  n008 -->|料盒处漏水| n009
  n009 --> n010
  n010 -->|原因| n011
  n011 --> n012
  n012 --> r001
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | dispatch | A2C300000000, A50100000000, A50100143000, A50100X16000 | true |

## Source Trace

- Source slide: Slide 1, Slide 14, Slide 36, Slide 31
- Original extracted text: `source-ppts/extracted-text/zip-new-folder_新建文件夹_5.洗衣机_洗干一体机故障树_V1.01.md`
- Original generated skill: `machine-troubleshooting-skills/batch-06/washer-dryer-skill-pack-v1/skills/washer-dryer-water-leak.md`
- Conversion status: `partial`
- Connector validation: `needs_source_confirmation`
