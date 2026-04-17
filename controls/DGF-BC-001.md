---
id: DGF-BC-001
title: "Endpoint removal without major version bump"
severity: high
category: breaking_change
detector: core.diff_engine_v2.ChangeType.ENDPOINT_REMOVED
fixture: fixtures/DGF-BC-001/
semver_impact: MAJOR
introduced_in: 0.0.1
status: draft
---

# DGF-BC-001: Endpoint removal without major version bump

## Rule

Removing a published endpoint (path + method combination) from an API
specification is a MAJOR semver event. In strict policy mode, the diff
engine's `ENDPOINT_REMOVED` change type must block merge.

## Why it matters

Existing clients that call the removed endpoint receive 404s at
runtime. The client cannot know the endpoint disappeared until a
request fails, at which point the blast radius is every consumer that
integrated the endpoint. This is the most common cause of post-deploy
integration outages in public APIs.

## Detector

The rule fires when `OpenAPIDiffEngine.compare(old_spec, new_spec)`
emits a `Change(type=ChangeType.ENDPOINT_REMOVED, severity="high")`
for any path present in `old_spec` but absent in `new_spec`.

See: `core/diff_engine_v2.py` — `ChangeType.ENDPOINT_REMOVED`.

## Reproducing the detection

```bash
delimit diff old.yaml new.yaml
# Expected: ENDPOINT_REMOVED change, severity=high, semver=MAJOR
```

## Remediation

One of:
1. Bump the API major version and document the removal in the migration guide.
2. Mark the endpoint deprecated (`deprecated: true`) for at least one
   minor release before removal, so consumers have a grace window.
3. Redirect the old path to a replacement at the gateway layer and
   keep the old path responding until the next major bump.

## Fixture

Not yet supplied. See release gate in `governance_framework/README.md`.
