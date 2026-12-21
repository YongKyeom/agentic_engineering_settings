---
name: work-plan
description: Create, update, or resume execution Plans for multi-step work. Keep scope, acceptance, current status, decisions, next actions, and evidence aligned across sessions. Small tasks need no Plan file unless requested.
---

# Work Plan

## Scope and authority

- Follow project precedence, language, paths, and tracking policy. Default to `docs/plan/YYYYMMDD_<slug>-plan.md` when unspecified; exclude execution Plans from commits until sharing is requested. Preserve explicit filenames and Git ignore rules.
- Update the same-topic active Plan. When replacing it, preserve and link the previous record without copying its whole body. Do not create a PRD or Handoff just because a Plan is needed.
- A Plan may carry agreed changes to existing ADR or design within the current work. Separate **current specification / agreed target and source / unconfirmed proposal**. Reflect lasting decisions and specifications in tracked sources with implementation; do not leave them only in a local Plan.

## First screen

Start with **current status → decisions → execution order**. Adapt [the template](templates/plan.md); use explicit status columns in both tables. If no decision items exist, say so. Omit unsupported cells; do not invent owners, estimates, or results.

- State the current baseline, overall status and scope, verdict, next action, and blockers or resume conditions. Include material unverified scope; move superseded baselines and attempts to evidence.
- Keep each task's owner, status, outcome/evidence, and next action in one row. Retain completed/excluded rows, required IDs, and important limits. Task names must make sense without IDs; avoid compressed logs.
- Distinguish a completed planning request from future implementation. Do not invent approval gates or infer agreement from silence.

## Status categories

Use these categories in the document's language unless the project explicitly defines others.

| Work status | Criterion |
|---|---|
| 예정 | In scope; not started. |
| 진행 | Started; actionable work remains. |
| 대기 | Dependency or decision blocks the next action; name the owner and unblock condition. |
| 완료 | Acceptance and required checks met; record evidence and limits. |
| 제외 | Removed from scope; record the reason and source. |

| Decision status | Criterion |
|---|---|
| 검토 중 | Option under investigation; no choice made. |
| 결정 대기 | Named decision owner must choose; record options and blocked work. |
| 확정 | Chosen by the user or within delegated authority; cite the source. |
| 보류 | Intentionally postponed; name the owner and revisit condition. |
| 기각 | Considered and not adopted; record reason and authority. |
| 철회 | Earlier proposal or decision retracted; retain reason and replacement. |

A settled decision is not completed work. Required blocked work prevents overall completion; independent ongoing work keeps it in progress. Reopen invalidated acceptance, preserving valid completed scope. Normalize current/touched legacy rows from evidence; do not bulk-rewrite history or infer approval from an old “complete” label.

## Work boundaries

| When | Update |
|---|---|
| Start or resume | Reconcile baseline and unfinished rows with current evidence; read only sources needed for the next authorized action. |
| Scope, decision, or blocker changes | Replace affected status and next action; preserve unresolved requirements and continue independent work. |
| Task or bundle finishes | Update the existing row and opening verdict; move superseded detail to evidence instead of appending dated status reports. |
| Pause or deliver | Make the opening and unfinished rows sufficient to resume: remaining work, unrun checks, external waits, preservation needs, next action. |

Each unfinished task needs scope, affected files/boundaries, dependencies, observable acceptance, and useful validation. Planned commands must say when they become runnable. Keep mutable status in the main table only.

## Empty projects

- Use the request and available contracts as sources; mark absent code, history, architecture, and runnable checks as absent. Establish problem/users, outcome, included/excluded scope, constraints, and normal/failure acceptance examples.
- Separate requirements, reversible assumptions, proposals, and blocking decisions. Propose minimal structure and dependencies; label uncreated paths and unrun commands. Plan initialization and the first runnable check before dependent implementation. Ask only for essential missing decisions.
- Read [the new-project example](references/new-project-example.md) when starting from an empty project. Its tools, paths, and choices are illustrative, not defaults for other projects.

## Evidence

- Keep detailed runs, reviews, and old reasoning in the project's evidence location. Preserve meaning, IDs, conditions, and resolvable links when moving content; retain a historical section if no evidence location exists.
- Identify checked version/scope, relevant inputs/configuration, method or command, actual result, and limits. Reuse valid checks. Distinguish local, simulated, real-model, external-system, and deployed results when relevant.
- Preserve successful and uncertain external-action receipts; process failure or session resumption does not authorize repeating the action.

Before reporting progress, ensure the opening and unfinished rows show what is true now, what remains, and the next authorized action.
