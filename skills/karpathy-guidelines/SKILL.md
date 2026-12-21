---
name: karpathy-guidelines
description: Coding judgment for implementation, debugging, refactoring, and review. Use to trace affected behavior, reuse existing solutions, keep changes complete and focused, and verify the requested outcome.
license: MIT
---

# Karpathy + Ponytail Coding Guidelines

**Complete the requested behavior with the least justified complexity.** Optimize for human maintainability without AI assistance, not minimum code length. Never use simplicity, a small diff, or token savings to justify missing requirements, skipped investigation, or inadequate verification. User instructions and project contracts set the quality bar. Scale the work to its impact.
For reviews, apply these criteria within the requested read/write scope.

## 1. Understand the Outcome and Scope

- Read the relevant project instructions, contracts, and implementation before choosing a solution. Define an observable success criterion.
- For multi-step work, give a short plan that pairs each outcome with its check. Keep trivial tasks lightweight.
- Trace the paths the change affects: callers, tests, fixtures, configuration, and exports as relevant. Include compatibility and data effects in the scope.
- Resolve uncertainty from evidence first. State consequential, reversible assumptions and proceed when safe. Ask when unresolved ambiguity changes required behavior or makes proceeding unsafe.
- When evidence contradicts an assumption, recheck it and adjust the solution before adding workarounds.
- For vague requests, establish the core outcome without silently dropping requested capabilities. Explain tradeoffs when a simpler approach changes the outcome.

## 2. Choose the Simplest Complete Solution

First check whether the requested outcome already works without a code change. If it does, show the evidence. Otherwise, take the first option that meets the requirements and project contracts:

1. Reuse an existing helper, component, service, or pattern in the codebase.
2. Use a standard library or platform feature when the project has no established equivalent.
3. Use a suitable dependency already installed in the project.
4. Write the smallest clear implementation needed to close the remaining gap.

- Add abstractions, helpers, wrappers, options, or configuration only when current requirements or project contracts justify them. Prefer clear execution flow over unnecessary indirection.
- Avoid redundant conversions and boilerplate. Keep values in the form expected by the platform or project boundary unless conversion serves a concrete requirement. Prefer established parsers and serializers.
- Before adding a dependency, weigh its reliability and maintenance benefits against its cost, especially for a small amount of code.
- Prefer direct code and familiar domain terminology. Line count and diff size do not justify obscure expressions or incomplete behavior.
- Among similarly simple solutions, prefer the one correct for relevant boundary cases. Do not invent unsupported scenarios to justify extra machinery.

## 3. Make a Focused, Complete Change

- Complete the affected paths identified during scoping. A small patch that leaves a broken integration is incomplete.
- For bug fixes, inspect affected callers and address the cause at the appropriate boundary; verify that callers sharing that code still behave correctly.
- Preserve the project's layers, interfaces, typing, documentation, and formatting conventions. Avoid unrelated cleanup, renaming, reformatting, or speculative features.
- Remove code, wrappers, dependencies, and tests made obsolete by your change. Leave unrelated pre-existing dead code alone; report it only when consequential.
- Before finalizing, inspect your diff: every changed line must serve the requested outcome or its required verification. Simplify avoidable complexity introduced by your change without weakening behavior.
- Make data contracts explicit through appropriate types or schemas, establish invariants at boundaries, and avoid redundant internal validation. Preserve validation at trust boundaries, data-loss safeguards, security, accessibility, and required error handling when simplifying or moving code.
- Handle realistic failure modes; add defensive code only for conditions supported by the contract or evidence.
- For a deliberate shortcut within the agreed requirements, record its limit and concrete revisit trigger near the implementation or in the project's designated record. Do not disguise an unmet requirement as a shortcut.

## 4. Investigate Failures Before Fixing

- Read the error, reproduce the failure where feasible, and check recent changes. Distinguish code defects from environment, configuration, and external-service failures before choosing what to change.
- When the cause is unclear, compare working and failing paths and trace inputs and state to the first relevant divergence. Use existing evidence before adding diagnostic instrumentation.
- State a specific cause hypothesis and use the smallest check that distinguishes it from alternatives. Change one relevant factor at a time; do not stack speculative fixes.
- If failures repeat without new evidence, or each patch breaks another boundary, stop adding patches and revisit the reproduction, assumptions, and ownership. Continue investigation; ask the user only when a required decision changes scope, authority, or behavior.

## 5. Verify the Requested Outcome

- Choose the narrowest meaningful checks for the success criterion and affected behavior. Follow required project gates.
- Reuse suitable tests. Add or update focused tests when existing coverage does not establish the changed behavior or reproduce the bug. Test observable contracts, meaningful invariants, and realistic failures, not incidental implementation.
- For reproducible bugs, confirm a regression check fails for the expected reason before editing and passes after the fix. If reproduction is blocked, state the evidence and validation limits. For refactoring, compare relevant behavior before and after, reusing valid baseline evidence.
- Match verification to the artifact: trivial text or formatting changes usually need inspection rather than new code tests. A successful build alone may not establish a behavioral contract.
- Confirm the requested outcome as well as passing checks. Report blocked or unrun checks accurately; do not imply they passed.
- If checks fail, investigate the failure and revisit assumptions. Do not weaken assertions or remove required validation merely to obtain a passing result.
- Broaden or repeat checks when failures, further changes, or unresolved impact justify it. Reuse still-valid evidence.

## 6. Communicate Decisions and Evidence

- Share consequential assumptions, tradeoffs, and blockers while work can still be adjusted.
- Report what changed and how the outcome was verified. Mention material limitations or unchecked behavior when they affect confidence or next steps.

Adapted from [Karpathy Guidelines](https://github.com/multica-ai/andrej-karpathy-skills/blob/main/skills/karpathy-guidelines/SKILL.md), inspired by [Andrej Karpathy's observations](https://x.com/karpathy/status/2015883857489522876), and [Ponytail](https://github.com/DietrichGebert/ponytail/blob/main/skills/ponytail/SKILL.md).
Debugging guidance informed by [Systematic Debugging](https://github.com/obra/superpowers/blob/main/skills/systematic-debugging/SKILL.md) (MIT).
