# Source Ingestion Report

## Summary

Two source archives were received and extracted into `source-ppts/raw/`.

| Source Archive | PPTX Count | Other Files |
| --- | ---: | --- |
| `1.zip` | 9 | PDF, XLSX, PNG fault-code references |
| `新建文件夹.zip` | 26 | PDF installation guide and PPTX guide |
| Total | 35 | 15 non-PPTX source/reference files |

## Inventory

The full PPTX inventory is available at:

```text
source-ppts/extracted-text/pptx-inventory.md
```

## Current Conversion Status

The following earlier sample device packs have been connected to actual source PPT text:

| Device Pack | Source PPT | Status |
| --- | --- | --- |
| `refrigerator-skill-pack-v1` | `source-ppts/raw/zip-new-folder/新建文件夹/1.普通冰箱故障树_V1.0.pptx` | partial |
| `warming-drawer-skill-pack-v1` | `source-ppts/raw/zip-new-folder/新建文件夹/暖碟抽屉V_1.0.pptx` | partial |
| `disinfection-cabinet-skill-pack-v1` | `source-ppts/raw/zip-new-folder/新建文件夹/消毒柜故障树_V1.0.pptx` | partial |
| `vacuum-cleaner-skill-pack-v1` | `source-ppts/raw/zip-new-folder/新建文件夹/吸尘器 V _1.0.pptx` | partial |

`partial` means source text and DC/action markers have been identified, but connector-level branch wiring still needs PPT visual validation before marking a flow as `converted`.

## Generated Full-Source Pass

All 35 extracted PPT files have now been converted into first-pass generated
Skill Packs under:

```text
machine-troubleshooting-skills/batch-03/
machine-troubleshooting-skills/batch-04/
machine-troubleshooting-skills/batch-05/
machine-troubleshooting-skills/batch-06/
machine-troubleshooting-skills/batch-07/
machine-troubleshooting-skills/batch-08/
machine-troubleshooting-skills/batch-09/
```

The generated index and ZIP outputs are:

```text
machine-troubleshooting-skills/generated-batches-index.md
machine-troubleshooting-skills/dist/
```

This pass generated 234 child skills. The status remains `partial` because it is
based on extracted PPT text, not visual validation of connector geometry or
business validation of external PDF/XLSX lookup meanings.

Each generated child skill includes extracted `decision_nodes` when source text
contains questions, branches, or action instructions. Related PDF/XLSX/PNG files
are linked to matching device packs for traceability, with parse status
recorded from `source-ppts/extracted-references/reference-inventory.md`: 12 PDFs
have basic extracted text, 2 XLSX files have extracted worksheet rows, and 1 PNG
is metadata-only.

## Next Conversion Rule

For every remaining source PPT:

1. Add the device to the batch router.
2. Add all top-level issue entries to the device coverage map.
3. Create child skills only for entries present in the source.
4. Preserve DC codes and service actions from the source text.
5. Keep `needs_source_confirmation: true` until branch geometry has been validated against the rendered PPT.
