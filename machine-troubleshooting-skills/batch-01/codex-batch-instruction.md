# Codex Batch Instruction

When converting Batch 01 PPT files:

1. Read the PPT outline and extract all major fault entries first.
2. Update `batch-coverage-map.md` before creating child skills.
3. Create one child skill per major entry.
4. Preserve source branch labels, user accept/reject nodes, ACC marks, dispatch marks, video marks, and DC codes.
5. Use `needs_source_confirmation: true` for unclear source nodes.
6. Do not change shared rules unless the source introduces a new cross-batch rule.
