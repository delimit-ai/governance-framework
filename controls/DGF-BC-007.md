---
id: DGF-BC-007
title: "Existing parameter became required"
severity: high
category: breaking_change
detector: core.diff_engine_v2.ChangeType.PARAM_REQUIRED_CHANGED
fixture: fixtures/DGF-BC-007/
semver_impact: MAJOR
introduced_in: 0.0.1
status: draft
---

# DGF-BC-007: Existing parameter flipped from optional to required

## Rule

Changing an existing parameter from `required: false` to `required: true` is a MAJOR semver event. Existing clients that omitted the parameter under the old contract will now receive 400 Bad Request.

## Why it matters

This is subtler than adding a new required parameter (DGF-BC-002). The parameter already existed, so static analyzers that only flag *new* required fields miss this. The detector specifically tracks the `required` flag transition on existing parameters.

## Detector

`OpenAPIDiffEngine.compare(old, new)` emits `Change(type=ChangeType.PARAM_REQUIRED_CHANGED)` when a parameter with the same name + location exists in both specs but flipped from `required: false` (or unset) in old to `required: true` in new.

## Reproducing the detection

```bash
delimit diff old.yaml new.yaml
# Expected: PARAM_REQUIRED_CHANGED change, severity=high, semver=MAJOR
```

## Remediation

1. Bump MAJOR.
2. Keep the parameter optional, enforce presence at the application layer with a deprecation warning in the response, and make it required one major bump later.
3. If the requirement is security-motivated (e.g. tenant scoping), document the security rationale in the migration guide and bump MAJOR immediately.
