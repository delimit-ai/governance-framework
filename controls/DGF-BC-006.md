---
id: DGF-BC-006
title: "Request parameter type changed"
severity: high
category: breaking_change
detector: core.diff_engine_v2.ChangeType.PARAM_TYPE_CHANGED
fixture: fixtures/DGF-BC-006/
semver_impact: MAJOR
introduced_in: 0.0.1
status: draft
---

# DGF-BC-006: Request parameter type changed

## Rule

Changing the `type` of an existing request parameter (e.g. `integer` → `string`, `string` → `boolean`) is a MAJOR semver event. Clients that serialize the parameter under the old type will produce payloads the server rejects or misinterprets.

## Why it matters

Strong-typed clients generate bindings from the spec. A type change in a parameter means every consumer regenerates their SDK or writes runtime casts to keep working. Silent type changes are among the most common causes of "it worked yesterday" integration failures.

## Detector

`OpenAPIDiffEngine.compare(old, new)` emits `Change(type=ChangeType.PARAM_TYPE_CHANGED)` when a parameter's `schema.type` differs between versions at the same `{path, method, parameter-name, in}` key.

## Reproducing the detection

```bash
delimit diff old.yaml new.yaml
# Expected: PARAM_TYPE_CHANGED change, severity=high, semver=MAJOR
```

## Remediation

1. Bump MAJOR and document the type change.
2. Introduce a new parameter with the new type while keeping the old one optional, then deprecate the old one across one MINOR cycle before removal.
3. Never silently change a type even if the wire format overlaps (e.g. `integer` → `number`) — downstream type systems disagree.
