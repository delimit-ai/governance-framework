# Changelog

Changes to the Delimit Governance Framework and the Delimit Swarm
Governance Charter published under `delimit-ai/governance-framework`.

## [1.1.0] — 2026-04-17

### Swarm charter

- Two gaps from v1.0.0 are now closed:
  - **Dashboard approval inbox** is live at `app.delimit.ai/dashboard/inbox`
    for Pro users. Work-order drafts from the read-only worker pool and
    multi-model deliberation transcripts surface in the same view with
    reason-required approve / reject actions.
  - **Deliberation threshold enforcement** is now blocking for strategic
    and social scope. When a scoped deliberation falls below the charter
    floor (`failure_policy.min_successful_for_consensus`, default 2),
    the engine returns an actionable error instead of running a
    deliberation it shouldn't trust. Operational scope preserves the
    existing degraded-quorum path so single-model reflection still
    works for the cheapest tier.
  - Grok is wired as the tiebreaker per the charter's Model selection
    section: when chat-login models deadlock on a strategic or social
    question, Grok is called once to break the tie. Every invocation
    lands in `~/.delimit/logs/grok_usage.jsonl`.
- Added a new gap — **Worker pool v2** (gated execution) — that must
  close before worker authority expands beyond read-only.

### DGF

No control changes in this release. 15/15 controls still passing per
`verify.py`.

## [1.0.0] — 2026-04-17

### Swarm charter

- Promoted the charter from `v0.1.0` (draft) to `v1.0.0` (published).
- Closed gaps shipped since v0.1.0:
  - Worker pool v1 — read-only drafters bounded by an allow/deny tool list.
  - Email approval channel — DMARC/SPF/DKIM passing, approval loop operational.
  - Public charter — this repo.
- Documented remaining gaps that must close before worker authority
  expands beyond read-only: mobile approval channel, deliberation
  threshold enforcement (blocking), dashboard approval inbox.
- Explicit license: CC-BY-4.0.
- Scrubbed host-local path references so the charter is self-contained
  for external readers.

### DGF

No control changes in this release. Current set: 15 breaking-change
controls (DGF-BC-001 through DGF-BC-015), each with fixture + expected
output. Run `python3 verify.py` to reproduce the pass set.

## [0.1.0] — 2026-04-14

- Initial DGF release: 15 breaking-change controls, fixtures, verify.py.
- Draft swarm charter (v0.1.0).
- AUDIT_PROGRAM.md playbook.
