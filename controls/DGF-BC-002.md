---
id: DGF-BC-002
title: "Required request parameter added"
severity: high
category: breaking_change
detector: core.diff_engine_v2.ChangeType.REQUIRED_PARAM_ADDED
fixture: fixtures/DGF-BC-002/
semver_impact: MAJOR
introduced_in: 0.0.1
status: draft
---

# DGF-BC-002: Required request parameter added

## Rule

Adding a new `required: true` parameter to an existing endpoint is a
MAJOR semver event. Existing clients that were sending a valid request
under the old contract will now receive 400 Bad Request errors because
they cannot know to supply the new parameter.

## Why it matters

Unlike optional additions, required additions change the contract
retroactively. The failure mode is identical to an endpoint removal
from the client's perspective: valid requests start failing.

## Detector

`OpenAPIDiffEngine.compare(old_spec, new_spec)` emits a
`Change(type=ChangeType.REQUIRED_PARAM_ADDED)` when a parameter exists
in `new_spec` with `required: true` but is absent in `old_spec`.

## Reproducing the detection

```bash
delimit diff old.yaml new.yaml
# Expected: REQUIRED_PARAM_ADDED change, severity=high, semver=MAJOR
```

## Remediation

1. Make the parameter optional with a sensible default, bumping MINOR.
2. Bump MAJOR and document the new requirement in the migration guide.
3. Stage the rollout: ship as optional in vN, then required in vN+1
   (requires deprecation workflow coordination).

## Fixture

Not yet supplied.
