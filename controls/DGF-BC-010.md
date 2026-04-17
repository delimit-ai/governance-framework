---
id: DGF-BC-010
title: "Request parameter removed"
severity: high
category: breaking_change
detector: core.diff_engine_v2.ChangeType.PARAM_REMOVED
fixture: fixtures/DGF-BC-010/
semver_impact: MAJOR
introduced_in: 0.0.1
status: draft
---

# DGF-BC-010: Request parameter removed

## Rule

Removing a parameter from an existing endpoint is a MAJOR semver event. Clients that populated the parameter will see their value silently dropped or rejected depending on the server's strict-mode configuration.

## Why it matters

Removing a parameter is rarely a pure cleanup — it usually implies the server no longer supports the functionality the parameter controlled. Clients that relied on that control flow break. This is distinct from a field removal in a request body (DGF-BC-003 covers response bodies; request body field removal would be a separate control).

## Detector

`OpenAPIDiffEngine.compare(old, new)` emits `Change(type=ChangeType.PARAM_REMOVED)` when a parameter with a given name + location exists in `old.parameters` but is absent in `new.parameters` for the same operation.

## Reproducing the detection

```bash
delimit diff old.yaml new.yaml
# Expected: PARAM_REMOVED change, severity=high, semver=MAJOR
```

## Remediation

1. Bump MAJOR and document the parameter removal + the functional change that motivated it.
2. Mark the parameter `deprecated: true` for one MINOR cycle before removing.
3. If the parameter is being replaced by a new one, document the mapping in the migration guide and accept both for one cycle.
