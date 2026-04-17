---
id: DGF-BC-005
title: "Enum value removed"
severity: high
category: breaking_change
detector: core.diff_engine_v2.ChangeType.ENUM_VALUE_REMOVED
fixture: fixtures/DGF-BC-005/
semver_impact: MAJOR
introduced_in: 0.0.1
status: draft
---

# DGF-BC-005: Enum value removed

## Rule

Removing a value from an enum field is a MAJOR semver event.
Existing clients that submit the removed value in a request will
receive 400 errors; clients that expect to handle the removed value
in a response may crash on receipt of an unrecognized new value if the
schema is tight.

## Why it matters

Enum changes are often treated as "just a string edit" and slip through
code review because they look cosmetic in a diff. They are not. Enums
are part of the API contract — adding a value is safe, removing one is
not.

## Detector

`OpenAPIDiffEngine.compare(old_spec, new_spec)` emits
`Change(type=ChangeType.ENUM_VALUE_REMOVED)` when a schema property
with an `enum:` list has fewer values in the new spec than the old,
specifically identifying the missing values.

## Reproducing the detection

```bash
delimit diff old.yaml new.yaml
# Expected: ENUM_VALUE_REMOVED change, severity=high, semver=MAJOR
```

## Remediation

1. Bump MAJOR.
2. Mark the enum value deprecated in documentation for at least one
   minor cycle before removal.
3. If the value must go for security reasons (e.g. unsafe auth type),
   bump MAJOR immediately and document in a CVE or security advisory.

## Fixture

Not yet supplied.
