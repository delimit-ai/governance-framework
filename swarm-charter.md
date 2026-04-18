# Delimit Swarm Governance Charter — v1.1.0

**Status**: published, 2026-04-17 (v1.0.0) · updated 2026-04-17 (v1.1.0)
**Scope**: all autonomous multi-model work performed by the Delimit platform
**Authority**: the multi-model deliberation engine is the central decision-making body — the "queen"
**Parent framework**: companion document to the Delimit Governance Framework (DGF)
**License**: CC-BY-4.0

---

## Why this charter exists

Delimit operates a swarm of AI models across three distinct activities: sensing (scanning signals), strategic triage (deliberating open ledger items), and execution (writing code, drafting outreach, posting comments). Without a written charter, the rules for "who can dispatch what" and "what requires founder approval" live implicitly in CLAUDE.md auto-trigger rules and the founder's in-session judgment. That works for a solo dev in the loop, but it is not a durable substrate for autonomous operation or external review.

This charter codifies the rules as they are enforced today in `~/.delimit/deliberation.policy.yaml`, `ai/loop_daemon.py`, `ai/agent_dispatch.py`, and the escalation rules section of `CLAUDE.md`. Changes to this charter require a 3-4 model strategic deliberation per the consensus threshold rule below.

## The three roles

### Queen (central decision authority)

The multi-model deliberation process — not any single model, not the founder, not the orchestrator session. Consensus is reached when the required number of models agree on a verdict within a bounded number of rounds. The queen's output is recorded as a transcript in `~/.delimit/deliberations/` and is the authoritative source for any action flowing from the decision.

### Workers (execution agents)

Any process that takes a concrete action: scanning a platform, ingesting a signal, dispatching a task, writing code, committing, pushing, posting a comment, sending a notification. Workers inherit their authority from the queen — they may only act on decisions the queen has produced or on activities the charter has pre-authorized (sensing, for example, is pre-authorized under bounded rate limits).

Workers are **specialized and sandboxed**. A worker whose role is drafting outreach cannot push commits. A worker whose role is lint/diff cannot post to social. The specialization is defined per worker at instantiation; escalation requires the queen.

### Founder (overseer)

The founder retains:
- Veto authority over any queued action (via `~/.delimit/pause_dispatch` file or equivalent)
- Merge authority for any commit destined for `main` in production repos
- Final approval for any action whose failure mode crosses the escalation line defined below
- Authority to update this charter (via deliberation)

## Consensus thresholds

| Scope | Minimum models | Target | Quorum floor |
|---|---|---|---|
| Strategic | 3 | 4 | 2 |
| Social (authority-bearing posts) | 3 | 4 | 2 |
| Operational | 2 | 2 | 2 |

"Strategic" covers positioning, roadmap, pricing, market, funding, hiring, acquisition, mission, brand. "Social" covers any public communication that speaks with Delimit's authority (GitHub comments on external repos, Twitter from `@delimit_ai`, Reddit posts from a branded account). "Operational" covers code fixes, refactors, test additions, cycle configuration, internal ledger triage.

The quorum floor applies when individual models fail. A strategic deliberation can proceed with 2 successful responses if the other 1–2 timed out or errored, but only if the successful responses unanimously agree. Split decisions at the floor trigger Grok as the tiebreaker (see model selection).

## Model selection

**Preferred** — chat-login MCP-bridged tools, used first:
- Claude (this session, via MCP bridge)
- Gemini CLI (free tier Google account)
- Codex CLI (ChatGPT Plus account)

**Fallback** — API-only models, used when chat-login is unavailable:
- Vertex AI (Gemini API via GCP)

**Restricted** — Grok (xAI API):
- Allowed ONLY for scope ∈ {strategic, social}
- Primary role: tiebreaker against shared-training-data bias in chat-login models
- Usage logged to `~/.delimit/logs/grok_usage.jsonl` for audit

Rationale: chat-login tools are cost-predictable, quota-managed at the account level, and do not require rotating API keys. API fallback exists for reliability but burns paid credits. Grok's social authority comes from being the X-native model and its independence from Google/Anthropic training data makes it a natural bias check for strategic decisions.

## Dispatch authority matrix

A worker may perform an action only if the queue has the authority listed in this table. The queen's deliberation output explicitly grants authority by naming the action in the verdict.

| Action | Authority required | Approval chain |
|---|---|---|
| Scan a public platform (X, GitHub, HN, Reddit) | Pre-authorized by this charter | None (rate-limited) |
| Ingest a signal into `~/.delimit/intel/` | Pre-authorized | None |
| Add a ledger item tagged `source=strategy_deliberation` | Queen (strategic deliberation produced a TASK line) | None beyond the deliberation |
| Add a ledger item from scan or manual | Pre-authorized | None |
| Dispatch a ledger item to the swarm queue | Queen (if task requires work beyond a single model's capability) OR pre-authorized for routine outreach | Router table |
| Draft a social reply (Twitter, Reddit, GitHub comment) | Pre-authorized | Founder email approval before post |
| Post a social reply | Founder approval required | Explicit email/chat confirmation |
| Commit to a non-`main` branch | Pre-authorized in interactive session | None |
| Push to `main` on a private repo | Founder approval (session-level OK sufficient) | Verbal/chat confirmation |
| Push to `main` on a public repo | Queen + founder approval at the moment of push | Must cite deliberation ID |
| Force-push, bypass branch protection, disable ruleset | STOP and escalate | Per CLAUDE.md 2026-04-07 postmortem rules |
| Update a floating tag (`v1`, `latest`) on a public repo | Full deploy gate chain + founder approval at moment | `security_audit → test_smoke → changelog → deploy_plan` |
| `npm publish` | Full deploy gate chain + founder approval at moment | Same as tag update |
| Switch GitHub accounts | PROHIBITED for delimit-ai work | Infracore only; crypttrx never for delimit |
| Modify MCP tool signatures | Queen (must consider Pro customer backcompat) | Deliberation + founder OK |
| Change storage format (ledger, memory, evidence) | Queen + founder at moment | Migration plan required |

## Kill switches

| Mechanism | Effect | Who can trigger |
|---|---|---|
| `touch ~/.delimit/pause_dispatch` | Halt all agent dispatches at the next cycle tick | Founder (any shell) |
| `DELIMIT_SIGNAL_GUARD=shadow` env var | Ledger guard logs violations instead of raising | Operator |
| `CronDelete <job_id>` | Stop a session-scoped cron loop | Founder |
| `build_loop_daemon(action="stop")` | Halt the server-side daemon | Founder |
| DLQ auto-pause at depth 20 | Automatic — writes `pause_dispatch` when the queue backs up | System |
| `loop_config(status="paused")` | Pause the session without stopping the process | Founder |

## Escalation line

The following actions MUST stop and re-confirm with the founder at the moment of escalation, never retroactively:

- Bypassing branch protection or disabling a repository ruleset
- Force-pushing to any branch on a public repo
- Switching GitHub accounts
- Disabling any of the kill switches above during an incident
- Overriding a "pull request required" rule
- Updating a floating tag on a public repo
- Publishing to npm
- Changing license validation or storage format

Pre-approval of a plan does NOT extend to unforeseen escalations. When
a planned step hits an unexpected gate (branch protection, ruleset,
account switch, force-push), the agent must stop and re-confirm at the
moment of escalation — not retroactively.

## Audit trail

Every deliberation, dispatch, push, and notification is recorded:

- Deliberations: `~/.delimit/deliberations/deliberation_YYYYMMDD_HHMMSS.json`
- Ledger changes: `~/.delimit/ledger/{operations,strategy,updates}.jsonl`
- Agent dispatches: `~/.delimit/agents/audit.jsonl`
- Notifications: `~/.delimit/logs/notify.log`
- Push events: git reflog + rulesets suite history on the host
- Grok usage: `~/.delimit/logs/grok_usage.jsonl`

These logs are append-only and retained indefinitely. The queen's transcripts are the authoritative explanation for any flagged action.

## Amendment process

This charter is versioned. Amendments require:
1. A strategic deliberation (3-4 model consensus) recording the proposed change and rationale
2. A commit to this file with the new version number
3. Mention in the weekly changelog
4. No amendment may be applied retroactively — amendments take effect from the commit date forward

## Known gaps (as of v1.1.0)

Worker authority is currently **read-only**. Workers draft work-orders;
execution stays with the overseer. The following gaps must close before
any expansion of worker authority beyond read-only operations:

- **Mobile approval channel** not deployed. Email + dashboard are the approval surfaces.
- **Worker pool v2** (gated execution) — design underway, not yet live. Will allow workers to execute approved work-orders against a bounded scope without the overseer having to paste the command by hand.

Closed since v0.1.0:

- Worker pool v1 (read-only drafters) — shipped, bounded by an allow/deny tool list.
- Email approval channel — DMARC/SPF/DKIM passing, approval loop operational.
- Public charter — this document, published under `delimit-ai/governance-framework`.
- Dashboard approval inbox — live at `app.delimit.ai/dashboard/inbox` for Pro users.
- Deliberation threshold enforcement — `deliberation.policy.yaml` is now **blocking** for strategic + social scope. Grok participates as a tiebreaker only when chat-login models split on a strategic/social question.

---

## Citable identifier

Cite this charter in DGF reports and external audits as:

> Delimit Swarm Governance Charter v1.1.0, delimit-ai, 2026-04-17.
> https://github.com/delimit-ai/governance-framework/blob/main/swarm-charter.md

Licensed CC-BY-4.0. Use, adapt, extend — with attribution.
