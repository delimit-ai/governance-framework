# Delimit Unsolicited Audit Program — v0.1

**Cadence**: 1 audit per week (Gemini refinement from 2-3/week — too ambitious for solo founder)
**Status**: active, 2 conversions to date (agentspec merged, harbor LGTM)
**Authority**: audits cite DGF control IDs from the published framework

## What this is

A formalized distribution channel where Delimit identifies open-source
projects that recently experienced painful, public API breakages and
publishes audit reports showing how the DGF would have caught the issue.
Each audit is a permanent, citeable artifact that demonstrates product
value without requiring a sales call, a named spokesperson, or any
paid promotion.

## Target selection criteria

Audit targets must meet ALL of these:

1. **Public repo** with a checked-in OpenAPI/Swagger/JSON Schema spec
2. **Recent pain event** — one of:
   - Breaking change that caused production outages (issues, post-mortems)
   - API version migration with known friction (migration guides, angry issues)
   - Schema drift between documentation and implementation
   - Security-adjacent spec change (removed auth, narrowed scopes)
3. **Sufficient stars/adoption** (>1K stars preferred, >5K ideal) so the
   audit reaches a meaningful audience
4. **Responsive maintainers** — evidence of active issue triage in the
   last 30 days. Dead repos waste effort.
5. **No prior negative interaction** — skip repos where outreach was
   rejected (Budibase, Netbox pattern from memory)

## Audit format

Each audit is delivered as a **GitHub issue** on the target repo:

### Title pattern
```
Suggestion: CI check for [spec type] [problem detected] on [spec path]
```

### Body structure
```markdown
## Context

[Reference 1-3 specific recent issues/PRs that demonstrate the pain.
Link to each. Quote the key complaint. Show we did our homework.]

## Suggestion

[Describe the CI check. Reference the specific DGF control IDs that
would catch each issue. Show the GitHub Action YAML — copy-pasteable,
zero config, advisory only.]

## Demo

[Link to a live demo PR on delimit-ai/delimit-action-demo showing
the check catching a similar breakage pattern.]

## What it catches

[Table: DGF control ID | What it detects | Severity]

Happy to open a PR if there's interest.
```

### What NOT to include
- No comparison to competitors (oasdiff, Spectral, Optic)
- No pricing or upsell language
- No "we" claims without shipped evidence
- No capability claims the tool can't back (pre-outreach capability-test gate per CLAUDE.md)
- No batch-submission (stagger timing per outreach anti-pattern feedback)

## Conversion playbook

### Phase 1: Issue (day 0)
Open the issue with the format above. Wait for maintainer response.
Do NOT open a PR immediately.

### Phase 2: Engagement (day 1-7)
If a maintainer responds positively:
- Answer questions concisely
- Offer to open a PR
- Wait for explicit "please open a PR" or similar

If a maintainer responds negatively or closes:
- Thank them, don't argue, move on
- Record in ledger as "closed" with the reason
- Do NOT retry on the same repo

If no response after 7 days:
- One polite follow-up comment ("checking in — happy to open a PR if there's interest")
- If still no response after 14 days, mark as dormant, move on

### Phase 3: PR (after maintainer invitation)
- Single workflow file, advisory only, scoped to the spec path
- Pin to `delimit-ai/delimit-action@v1`
- DCO sign-off included
- If release-note label or other CI gate blocks merge, nudge once after 3 days

### Phase 4: Post-merge (if merged)
- Thank the maintainer (brief, not salesy)
- Do NOT announce on social before the maintainer does
- Add as adoption receipt to DGF README + landing page after 7 days
- Record in ledger as conversion

## Current scorecard

| Target | Stars | Issue/PR | Status | Date |
|---|---|---|---|---|
| agents-oss/agentspec | — | PR #39 | **MERGED** | 2026-04-16 |
| goharbor/harbor | 24K | PR #23089 | LGTM, awaiting label | 2026-04-13 |
| calcom/cal.com | 40K | #28754 | open, engagement | 2026-04-09 |
| activepieces/activepieces | 21K | #11667 | dormant | 2026-03-11 |
| opencost/opencost | 20K | #3655 | dormant | 2026-03-29 |
| budibase/budibase | 27K | #18249 | **closed not_planned** | — |
| netbox-community/netbox | 20K | #21639 | **deleted** | — |

## Candidate targets (Week 3-4 pipeline)

Identify from:
1. GitHub trending in API/backend categories
2. HN/Reddit threads about "API broke my integration"
3. Signal corpus (`delimit sense digest`) — targets with high relevance_score
4. OpenAPI.tools directory — repos with checked-in specs
5. Prior outreach target list (20 repos with checked-in specs per memory)

Priority targets already identified:
- logto-io/logto#8615 — SDK type generation breaks on unvalidated OpenAPI changes
- ory/hydra#4089 — empty version field in api.json/openapi.yaml
- windmill-labs/windmill#8719 — "Does CI catch breaking changes between releases?"

## Governance

- Each audit issue/PR requires a ledger item BEFORE opening
- Pre-outreach capability-test gate: run `delimit lint` / `delimit diff`
  against the target repo's actual spec. If the tool fails or returns
  empty, do NOT ship the claim. Fix the gap first.
- Vary issue format and stagger timing (Prowlarr lesson: batch-submission
  gets flagged as LLM pattern)
- All outreach from the `infracore` account (never `crypttrx`)

## Metrics

Track weekly:
- Issues opened (target: 1/week)
- Maintainer response rate (target: >50%)
- PR invitation rate (target: >30% of responses)
- Merge rate (target: >50% of PRs)
- Time to merge (target: <14 days)

## Amendment

Changes to this playbook require a 2-model operational deliberation
per the swarm charter. Record amendments in the ledger with the
deliberation transcript reference.
