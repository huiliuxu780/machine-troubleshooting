# Production Readiness Report

- Mode: `pilot`
- Blockers: `0`
- Warnings: `2`
- Generated batches: `7`
- Device routers: `35`
- Child skills: `234`
- Partial skills: `234`
- Reference files: `15`

## Reference Coverage

- Types: `{"pdf": 12, "xlsx": 2, "png": 1}`
- Parse status: `{"parsed_basic_pdf_text": 12, "parsed_xlsx_xml": 2, "metadata_only": 1}`

## Gate Results

| Check | Status | Detail |
| --- | --- | --- |
| pptx inventory count | PASS | 35 / 35 |
| generated batch count | PASS | 7 / 7 |
| device router count | PASS | 35 / 35 |
| child skill count | PASS | 234 / 234 |
| reference inventory count | PASS | 15 / 15 |
| child skill required fields | PASS | 0 files missing required fields |
| pilot confirmation guardrail | PASS | 234 partial skills keep needs_source_confirmation guardrails |
| partial conversion boundary | WARN | 234 skills still require source confirmation |
| pilot converted status | PASS | partial skills allowed only with source confirmation guardrails |
| source extract pointers | PASS | 0 missing source pointers |
| extracted reference paths exist | PASS | 0 missing extracted linked paths |
| all references linked | PASS | 15 linked, 0 unlinked |
| reference parse coverage | PASS | {'parsed_basic_pdf_text': 12, 'parsed_xlsx_xml': 2, 'metadata_only': 1} |
| png parse boundary | WARN | 1 PNG remains metadata-only and must not be treated as decoded fault logic |
| zip integrity | PASS | 9 zip files checked |
| stale readiness wording | PASS | 0 files with stale wording |
| generated TODO markers | PASS | 0 generated/documentation files with TODO/TBD/FIXME |

## Production Interpretation

- `pilot` mode means the packs are suitable for controlled production trial only when operators keep `needs_source_confirmation: true` and escalate uncertain branches.
- `strict` mode means every flow should be visually validated against the original PPT connector geometry and marked `converted`; the current generated pass is not expected to pass strict mode yet.
- PDF/XLSX extracts are trace evidence. Fault-code meanings must be business-validated before removing confirmation guardrails.
