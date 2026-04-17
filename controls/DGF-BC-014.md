---
id: DGF-BC-014
title: "Response status code removed"
severity: high
category: breaking_change
detector: core.diff_engine_v2.ChangeType.RESPONSE_REMOVED
fixture: fixtures/DGF-BC-014/
semver_impact: MAJOR
introduced_in: 0.0.1
status: draft
---

# DGF-BC-014: Response status code removed

## Rule

Removing a documented response status code from an endpoint is a MAJOR semver event. Clients that handle the removed code (e.g. 200 OK) will break when the server no longer returns it.

## Why it matters

This usually shows up when a POST endpoint changes from returning `200 OK` to only returning `201 Created`, or when a `204 No Content` case is consolidated to a `200 OK`. Typed clients that exhaustively match status codes fall through to their default handler and mis-handle the unexpected code.

## Detector

`OpenAPIDiffEngine.compare(old, new)` emits `Change(type=ChangeType.RESPONSE_REMOVED)` when a status code exists in `old.responses` for an operation but is absent in `new.responses`.

## Reproducing the detection

```bash
delimit diff old.yaml new.yaml
# Expected: RESPONSE_REMOVED change, severity=high, semver=MAJOR
```

## Remediation

1. Bump MAJOR and document the removed code + its replacement.
2. Keep the old code in the response set even if the server never actually returns it, mark it deprecated for one MINOR cycle.
3. Prefer to *add* status codes (non-breaking) over *consolidating* them.
