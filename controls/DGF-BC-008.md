---
id: DGF-BC-008
title: "Required field added to request body"
severity: high
category: breaking_change
detector: core.diff_engine_v2.ChangeType.REQUIRED_FIELD_ADDED
fixture: fixtures/DGF-BC-008/
semver_impact: MAJOR
introduced_in: 0.0.1
status: draft
---

# DGF-BC-008: Required field added to request body schema

## Rule

Adding a new field to a request body schema and marking it `required` is a MAJOR semver event. Existing clients do not know to populate the field, so their previously-valid requests start failing validation.

## Why it matters

This is the body-schema analogue of DGF-BC-002 (required query param added). Request body mutations land here. The danger is identical: valid-yesterday requests fail today, and there is no way for the client to know until a request is rejected.

## Detector

`OpenAPIDiffEngine._compare_schema_deep()` emits `Change(type=ChangeType.REQUIRED_FIELD_ADDED)` when a property appears in `new.required` but not in `old.required` AND the property also did not exist in `old.properties`.

## Reproducing the detection

```bash
delimit diff old.yaml new.yaml
# Expected: REQUIRED_FIELD_ADDED change, severity=high, semver=MAJOR
```

## Remediation

1. Bump MAJOR.
2. Add the field optional first, fill server-side defaults for one MINOR cycle, then mark required in the following MAJOR.
3. If the field is security-mandated (e.g. idempotency key), bump MAJOR immediately and document in the security advisory.
