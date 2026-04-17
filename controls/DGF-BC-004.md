---
id: DGF-BC-004
title: "Type changed on request or response field"
severity: high
category: breaking_change
detector: core.diff_engine_v2.ChangeType.TYPE_CHANGED
fixture: fixtures/DGF-BC-004/
semver_impact: MAJOR
introduced_in: 0.0.1
status: draft
---

# DGF-BC-004: Type changed on request or response field

## Rule

Changing the `type` (or `format`) of a field from one primitive to
another (e.g. `integer` → `string`, `number` → `boolean`) is a MAJOR
semver event, regardless of whether the change is "compatible" at the
JSON-wire-format level.

## Why it matters

Type changes break client deserialization. Even seemingly lossless
changes — `integer` → `string`, where the number is just quoted — will
crash a strongly-typed client that expects an `int`. The most insidious
cases are silent widening or narrowing where the wire format looks
similar but the semantic meaning differs.

## Detector

`OpenAPIDiffEngine.compare(old_spec, new_spec)` emits
`Change(type=ChangeType.TYPE_CHANGED)` when a schema property's `type`
field differs between old and new.

## Reproducing the detection

```bash
delimit diff old.yaml new.yaml
# Expected: TYPE_CHANGED change, severity=high, semver=MAJOR
```

## Remediation

1. Bump MAJOR.
2. Introduce a new field with the new type alongside the old one,
   deprecate the old field for a minor cycle, then remove.
3. Never reuse a field name with a different type — clients may cache
   the schema and never re-learn the shape.

## Fixture

Not yet supplied.
