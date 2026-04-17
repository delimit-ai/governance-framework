---
id: DGF-BC-009
title: "HTTP method removed from endpoint"
severity: high
category: breaking_change
detector: core.diff_engine_v2.ChangeType.METHOD_REMOVED
fixture: fixtures/DGF-BC-009/
semver_impact: MAJOR
introduced_in: 0.0.1
status: draft
---

# DGF-BC-009: HTTP method removed from endpoint

## Rule

Removing a single HTTP method from an endpoint (e.g. dropping `DELETE /users/{id}` while keeping `GET /users/{id}`) is a MAJOR semver event. Clients that used the removed verb receive 405 Method Not Allowed at runtime.

## Why it matters

Similar to endpoint removal (DGF-BC-001) but lower blast radius in scope and harder to detect visually since the path still exists. The diff engine catches this because it walks `paths[x].operations` per-method.

## Detector

`OpenAPIDiffEngine.compare(old, new)` emits `Change(type=ChangeType.METHOD_REMOVED)` when a `{path, method}` exists in `old.paths` but the method is absent in `new.paths[path]`.

## Reproducing the detection

```bash
delimit diff old.yaml new.yaml
# Expected: METHOD_REMOVED change, severity=high, semver=MAJOR
```

## Remediation

1. Bump MAJOR and document the removed verb.
2. Deprecate the method via `deprecated: true` in the operation for at least one MINOR release before removal.
3. Return a `410 Gone` with a Sunset header pointing at the replacement endpoint for one cycle after removal.
