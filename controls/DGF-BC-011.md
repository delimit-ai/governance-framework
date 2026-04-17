---
id: DGF-BC-011
title: "Security requirement removed from endpoint"
severity: high
category: breaking_change
detector: core.diff_engine_v2.ChangeType.SECURITY_REMOVED
fixture: fixtures/DGF-BC-011/
semver_impact: MAJOR
introduced_in: 0.0.1
status: draft
---

# DGF-BC-011: Security requirement removed from endpoint

## Rule

Removing a security requirement from a previously-protected endpoint (e.g. dropping `bearerAuth` from an operation that required it) is a MAJOR semver event. The endpoint's security posture changed in a user-visible way.

## Why it matters

Clients that authenticated against the old requirement may still work, but the security boundary shifted. Downstream security analysis (pen tests, SOC audits) needs to know the endpoint went from authenticated to anonymous. Gateways and intermediary middleware that enforce auth scope based on the spec may crash. This is often accidental (a deleted `security:` block).

## Detector

`OpenAPIDiffEngine.compare(old, new)` emits `Change(type=ChangeType.SECURITY_REMOVED)` when the `security` array on an operation is narrower in `new` than in `old`, or when a global security scheme referenced by the operation is removed from `components.securitySchemes`.

## Reproducing the detection

```bash
delimit diff old.yaml new.yaml
# Expected: SECURITY_REMOVED change, severity=high, semver=MAJOR
```

## Remediation

1. If the removal is intentional (public endpoint), bump MAJOR and document the auth change.
2. If accidental, restore the security requirement before shipping.
3. For endpoints that move from auth to public, consider keeping the auth requirement as optional for one MINOR cycle to avoid breaking middleware.
