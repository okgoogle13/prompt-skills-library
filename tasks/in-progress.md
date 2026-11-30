# In progress

## P1-011: Pilot the run-screen-review Chrome skill

- Status: in-progress
- Milestone: M2 (pilot; not counted toward M2 until approved)
- Depends on: none (owner decision to pilot before P1-001; see Scope note)

### Outcome

One review-screening skill exists as a draft card, is saved in Chrome, and has been tried on three contrasting real reviews, with the friction recorded.

### Done when

- [x] `skills/chrome-gemini/run-screen-review.skill-card.yaml` exists as `status: draft` (commit 1fe362d)
- [ ] Skill saved in Chrome from the card's `prompt_template`; edit and `/` invocation confirmed in the live build
- [ ] Tried on 3 contrasting pages: explicit self-purchase disclosure; no acquisition information; affiliate-funded with loaned or gifted unit
- [ ] For each page, the 2-3 passages flagged in section 7 opened and the Eligible/Quarantined/Excluded call checked by the owner
- [ ] Friction and defects recorded below; card edited at most once per defect
- [ ] Decision recorded: approve, edit, or defer

### Scope note

This task is outside the P1-001 to P1-010 sequence. `source_refs` cites the repo's Chrome rework proposal and Google's Chrome skills help page, not a normalized knowledge artifact, so it cannot meet the P1-007 approval criteria as written. The card sits at `skills/chrome-gemini/run-screen-review.skill-card.yaml`, not the `<name>/skill-card.yaml` layout used in the backlog; reconcile before approval. Not validated by `scripts/validate_cards.py`, which only checks `examples/`.

### Evidence

Commit 1fe362d (draft card). Test results: pending.

### Update: 2026-12-01

- Done: draft card committed
- Evidence: skills/chrome-gemini/run-screen-review.skill-card.yaml (commit 1fe362d)
- Remaining: Chrome copy; three-page trial; friction log; decision
- Blocked by: none
- Next: create the Chrome skill from `prompt_template` and run it on the first page

---

## Template

## [TASK-ID]: <verb-led title>

- Status: in-progress
- Milestone: M<number>
- Depends on: <task ID or none>

### Outcome

<One observable result.>

### Done when

- [ ] <specific check — file path or command output level>
- [ ] <specific check>

### Evidence

<file, test, source, diff, or decision record — filled on completion>

### Update: YYYY-MM-DD

- Done: <observable result>
- Evidence: <path, test, source, or commit>
- Remaining: <unfinished work>
- Blocked by: <blocker or none>
- Next: <one next action — not a general intention>
