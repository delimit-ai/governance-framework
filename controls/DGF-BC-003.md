---
id: DGF-BC-003
title: "Field removed from response schema"
severity: high
category: breaking_change
detector: core.diff_engine_v2.ChangeType.FIELD_REMOVED
fixture: fixtures/DGF-BC-003/
semver_impact: MAJOR
introduced_in: 0.0.1
status: draft
---

# DGF-BC-003: Required field removed from response schema

## Rule

Removing a **required** field from a response schema is a MAJOR
semver event. Existing clients that read the field will receive
`undefined` (JS), `KeyError` (Python), or null-pointer crashes
(typed languages) depending on how they deserialize.

Optional field removal is a lower-severity change (non-breaking
under most schema versioning rules, since absent-is-allowed). The
detector only flags removals of fields listed in the schema's
`required` array — the engine's current behavior.

## Why it matters

Response schema removals are especially dangerous because the detector
runs on the spec, not the code — consumers who hand-roll their client
from the published OpenAPI spec are silently exposed. A breaking
response change is not visible at request time; it only manifests when
the client tries to read the missing field, often in a downstream
pipeline stage.

## Detector

`OpenAPIDiffEngine.compare(old_spec, new_spec)` walks the response
schema tree and emits `Change(type=ChangeType.FIELD_REMOVED)` when a
property present in the old schema is absent in the new one.

## Reproducing the detection

```bash
delimit diff old.yaml new.yaml
# Expected: FIELD_REMOVED change, severity=high, semver=MAJOR
```

## Remediation

1. Bump MAJOR and document the removal.
2. Deprecate the field (OpenAPI `deprecated: true`) for one minor release
   before removal, giving consumers a grace window.
3. Replace the field with a new field and populate both for one minor
   release (double-emit pattern) before removing the old one.

## Fixture

Not yet supplied.
