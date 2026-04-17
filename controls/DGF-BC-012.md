---
id: DGF-BC-012
title: "Field maxLength decreased"
severity: high
category: breaking_change
detector: core.diff_engine_v2.ChangeType.MAX_LENGTH_DECREASED
fixture: fixtures/DGF-BC-012/
semver_impact: MAJOR
introduced_in: 0.0.1
status: draft
---

# DGF-BC-012: Field maxLength decreased

## Rule

Reducing `maxLength` on a string field from a larger value to a smaller one is a MAJOR semver event. Existing clients that submit strings within the old bound but over the new bound receive 400 Bad Request.

## Why it matters

String length constraints are contract. A client that stores a description up to 500 characters and submits to an endpoint with `maxLength: 500` suddenly fails when the spec changes to `maxLength: 250`. This class of change is rare but catastrophic because it doesn't look like a breaking change on visual diff.

## Detector

`OpenAPIDiffEngine._compare_schema_deep()` emits `Change(type=ChangeType.MAX_LENGTH_DECREASED)` when a schema property has `maxLength` defined in both old and new AND `new.maxLength < old.maxLength`.

## Reproducing the detection

```bash
delimit diff old.yaml new.yaml
# Expected: MAX_LENGTH_DECREASED change, severity=high, semver=MAJOR
```

## Remediation

1. Bump MAJOR and document the new limit.
2. Truncate server-side and return a deprecation warning for one MINOR cycle.
3. Avoid this class of change entirely: prefer a new field with the tighter constraint, deprecate the old one.
