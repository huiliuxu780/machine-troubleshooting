# Codex Batch Instruction

When converting Batch 02 PPT files:

1. Extract all entries from the PPT before generating child skills.
2. Update `batch-coverage-map.md` with source file and page/node references.
3. Preserve E code, display, accessory, ACC, dispatch, video, and user accept/reject logic.
4. Mark ambiguous branches with `needs_source_confirmation: true`.
5. Keep device-specific logic inside the device pack.
