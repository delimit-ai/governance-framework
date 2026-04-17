---
id: DGF-BC-015
title: "OAuth2 scope removed from endpoint"
severity: high
category: breaking_change
detector: core.diff_engine_v2.ChangeType.SECURITY_SCOPE_REMOVED
fixture: fixtures/DGF-BC-015/
semver_impact: MAJOR
introduced_in: 0.0.1
status: draft
---

# DGF-BC-015: OAuth2 scope removed from endpoint

## Rule

Removing a scope from the security requirement of an endpoint (e.g. dropping `write` from `oauth2: [read, write, admin]` on an operation) is a MAJOR semver event. Clients whose tokens are scoped only to the removed scope lose access.

## Why it matters

Narrower than SECURITY_REMOVED (DGF-BC-011). The auth requirement still exists but the scope set narrowed. Tokens that used to work now return 403 Forbidden. Documentation generators and SDK builders that reflect scope lists in their auth helpers get out of sync silently.

## Detector

`OpenAPIDiffEngine.compare(old, new)` emits `Change(type=ChangeType.SECURITY_SCOPE_REMOVED)` when an operation's security requirement lists the same scheme in both versions but the scope list in `new` is a strict subset of the scope list in `old`.

## Reproducing the detection

```bash
delimit diff old.yaml new.yaml
# Expected: SECURITY_SCOPE_REMOVED change, severity=high, semver=MAJOR
```

## Remediation

1. Bump MAJOR and document the removed scope.
2. If the scope is being split (e.g. `write` → `write:comments` + `write:posts`), keep the old scope accepting all the new narrower scopes for one MINOR cycle.
3. Token-issuance flows must be audited before removing scopes — a scope removal often requires a corresponding identity-provider config change.
