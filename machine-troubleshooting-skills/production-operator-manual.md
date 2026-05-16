# Production Operator Manual

This manual is for controlled production pilot use of the generated machine
troubleshooting skill packs.

## Pilot Positioning

Use the packs as an operator-side assistant for routing, question sequencing,
source traceability, and service-action suggestions. Do not use them as a fully
autonomous customer-facing repair decision engine.

## Start Of Case

1. Capture the user's original symptom text.
2. Identify the product category before choosing an issue skill.
3. Open the matching batch `global-router.md`, then the device `device-router.md`.
4. Select exactly one child skill for the current issue.
5. Record the child skill path in the case note.

## During Diagnosis

- Ask one diagnostic question at a time.
- Preserve the user's exact error code, display text, indicator behavior, sound, smell, leak, or failure timing.
- Use the child skill's `decision_nodes` as the source-derived question pool.
- Keep `needs_source_confirmation: true` visible for every generated `partial` flow.
- Stop self-help and escalate when the case involves gas safety, internal electrical work, teardown, warranty, cost, or unclear model-specific instructions.

## Output Fields To Record

```yaml
case_output:
  original_symptom: string
  detected_device_router: string
  selected_child_skill: string
  source_file: string
  source_slides: []
  dc_code: string | null
  action_type: self_help | acc | dispatch | close | transfer | unknown
  video_required: true | false
  needs_source_confirmation: true
  operator_decision: accepted | corrected | rejected | manual_triage
  correction_note: string | null
```

## Action Interpretation

- `self_help`: operator may guide only low-risk external checks from the source flow.
- `acc`: operator should follow the company's ACC handling policy.
- `dispatch`: operator may recommend service dispatch only after source confirmation and company dispatch policy checks.
- `transfer`: operator should transfer to the correct specialist queue.
- `unknown`: operator must manually triage before giving a final action.

## Daily Review

Review every pilot day:

- total routed cases
- route acceptance rate
- corrected route count
- rejected route count
- manual triage count
- dispatch disagreement count
- DC code disagreement count
- safety escalation count

## Stop Conditions

Pause pilot use for the affected pack if any of these occur:

- safety-sensitive wrong action
- repeated wrong route for the same product or issue
- operator cannot trace a suggestion back to a source file and child skill
- route acceptance drops below the pilot threshold agreed by the business owner

## Promotion To Strict Production

A pack can move out of pilot only after:

- PPT visual connector geometry is reviewed for selected flows.
- PDF/XLSX/PNG fault-code meanings are validated by the business owner.
- Critical routes have live-case sampling.
- Selected child skills are changed from `conversion_status: partial` to `converted`.
- `python3 scripts/validate_production_readiness.py --mode strict` passes for the promoted scope.
