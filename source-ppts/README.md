# Source Material Policy

This repository intentionally does not publish original source files or source
extraction intermediates. Keep these paths local-only:

- `source-ppts/raw/`
- `source-ppts/extracted-text/`
- `source-ppts/extracted-references/`

The pushed repository should contain the generated documentation, scripts,
skill packs, runbooks, reports, and ZIP deliverables only.

## Local Source Archives

| Archive | Extracted Folder | Notes |
| --- | --- | --- |
| `/Users/mac/Downloads/1.zip` | `source-ppts/raw/zip-1/` | Contains GGN PPT fault trees plus PDF/XLSX/PNG code references. |
| `/Users/mac/Downloads/新建文件夹.zip` | `source-ppts/raw/zip-new-folder/` | Contains additional product PPT fault trees plus installation guide materials. |

## Local Extraction Inventory

- PPTX files extracted: 35
- Inventory: `source-ppts/extracted-text/pptx-inventory.md`
- Per-deck extracted text: `source-ppts/extracted-text/*.md`

## Extraction Method

The zip archives were extracted with `bsdtar` to preserve Chinese file names. PPTX text was extracted directly from the OpenXML slide XML with:

```text
scripts/extract_pptx_text.py
```

## Conversion Note

The extracted text is suitable for identifying entries, customer questions, DC codes, ACC/dispatch/video marks, and talk tracks. Exact branch wiring should still be validated against rendered PPT slides because raw XML text does not preserve all connector geometry.
