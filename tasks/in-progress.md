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

### Update: 2026-12-07

- Done: Chrome copy created at `skills/chrome-gemini/catalog/run-screen-review/SKILL.md` (frontmatter `name`, `description`, `icon`; no `chrome_skill_id` until saved in Chrome). `build_skills.py` emits `dist/uploads/06-chrome-gemini-txt/run-screen-review.txt`; `build_skills.py`, `--validate-only`, `validate_cards.py`, `build_registry.py --check` and unit tests all pass.
- Path decision: catalog `SKILL.md` is the Chrome export source (the only path `collect_chrome_catalog` reads); the flat card stays as the metadata record because `validate_cards.py` and the catalog do not read `skills/chrome-gemini/*.skill-card.yaml`. Not a duplicate: card = metadata, SKILL.md = shipped prompt. Keep the two bodies in step by hand.
- Trial: NOT run. Claude has no Chrome/Gemini access. A fetch-based simulation also failed: the sub-agent has no local file access so it could not load the skill, and two guessed URLs (techradar.com/reviews/sony-wh-1000xm5, soundguys.com/sony-wh-1000xm5-review-135619/) returned 404. No results are recorded; none are claimed.
- Friction so far (design only, untested): the card's section 7 needs the owner to open passages by hand; the Chrome copy drops "ask nothing" and "no follow-ups" into explicit lines because the built-in catalog skills append follow-up questions by default.
- Remaining: save skill in Chrome from SKILL.md; run on the three page types above; owner checks verdicts; record friction per page here; decide approve/edit/defer; then move to `tasks/done.md`.
- Blocked by: owner trial in Chrome
- Next: in Chrome, open chrome://skills, create `run-screen-review` from the SKILL.md body, run on a self-purchase page (e.g. an RTINGS review)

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
