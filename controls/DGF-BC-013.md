---
id: DGF-BC-013
title: "Field minLength increased"
severity: high
category: breaking_change
detector: core.diff_engine_v2.ChangeType.MIN_LENGTH_INCREASED
fixture: fixtures/DGF-BC-013/
semver_impact: MAJOR
introduced_in: 0.0.1
status: draft
---

# DGF-BC-013: Field minLength increased

## Rule

Raising `minLength` on a string field is a MAJOR semver event. Existing clients that submit short-but-previously-valid strings receive 400 Bad Request.

## Why it matters

Common case: password fields where the minimum length is raised for security reasons. This is a legitimate reason for the change but must bump MAJOR. The failure mode is frustrating for users ("my password worked yesterday") so the migration guide must be visible.

## Detector

`OpenAPIDiffEngine._compare_schema_deep()` emits `Change(type=ChangeType.MIN_LENGTH_INCREASED)` when a schema property has `minLength` defined in both old and new AND `new.minLength > old.minLength`.

## Reproducing the detection

```bash
delimit diff old.yaml new.yaml
# Expected: MIN_LENGTH_INCREASED change, severity=high, semver=MAJOR
```

## Remediation

1. Bump MAJOR and document the new minimum, especially if security-motivated.
2. For passwords and secrets, consider accepting the old minimum for one MINOR cycle while forcing a re-entry at login — gives users a chance to update.
3. Avoid silent tightening — always document and communicate.
