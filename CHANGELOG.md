# Changelog

Changes to the Delimit Governance Framework and the Delimit Swarm
Governance Charter published under `delimit-ai/governance-framework`.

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
