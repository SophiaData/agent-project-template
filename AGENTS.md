# Engineering standards

This repository is a stack-neutral engineering standards template. These rules apply to every contributor and coding assistant. This file is the concise entry point; the linked documents own the detailed standards.

## Before changing code

- Read docs/architecture.md, docs/coding-standards.md, docs/development.md and docs/testing.md. Read the relevant technology profile under docs/standards/.
- Read the applicable rules in docs/defensive-patterns/ before changing shared state, asynchronous lifecycles, resource ownership, retries, SQL/data grain, streaming guarantees or schema contracts.
- Read docs/agent-governance.md and docs/instruction-chain-governance.md before editing AGENTS.md, CLAUDE.md, subtree instruction files or Skills.
- Trace the existing implementation, callers, tests, configuration and deployment path before proposing a change.
- State scope, non-goals, acceptance criteria and compatibility or data risks for substantive work.

## Engineering rules

- Preserve module ownership and dependency direction. When a dependency boundary changes, update docs/architecture.md and the owning architecture check. Put behavior beside the capability that owns its data and lifecycle.
- Prefer the smallest complete change. Avoid speculative abstractions, duplicate representations and unrelated refactors.
- Make contracts explicit: types, inputs, outputs, invariants, ownership, side effects and failure behavior.
- Handle closed discriminated unions exhaustively and fail loudly on unknown values; for open or forward-compatible unions, document whether unknown values are preserved, ignored or rejected and make that outcome observable. Parse configuration and defaults at the boundary and fail at the earliest point a misconfiguration is knowable.
- Validate untrusted inputs at real trust boundaries. Do not add redundant validation to trusted, typed same-process calls without a demonstrated need.
- Treat asynchronous work, concurrency, cancellation, resource cleanup and shutdown as correctness requirements.
- Handle failures explicitly. Do not silently swallow errors or retry operations without proving safe repetition.
- When changing a public or shared contract, enumerate repository consumers and migrate or adapt each one before declaring the producer change complete.
- Protect credentials and sensitive data. Never commit secrets or expose them in logs, fixtures, screenshots or PRs.
- Add or update regression tests for behavior changes. Tests must assert observable behavior, not merely repeat implementation details. For agent or automation work, verify resulting files, persisted state or external effects independently; never rely on the agent's self-report alone.
- Update the owning documentation and compatibility notes in the same change. Read docs/AGENTS.md when editing documentation. Record durable design decisions in docs/decisions/.
- For every change, identify the owning documentation, tests and compatibility evidence; a valid `No update required` decision must state why. Generated references require a declared source, generator, no-manual-edit boundary and freshness check.
- Report only checks actually run. Distinguish PASS, FAIL, NOT RUN and BLOCKED; include environment and relevant evidence. Do not claim a check is green from an older commit after code or dependency changes.

## Delivery boundaries

- Work on a focused topic branch and preserve unrelated changes.
- Review the actual diff against the intended scope before opening a PR.
- CI and AI review are evidence, not authorization to merge, deploy, release or publish.
- Do not modify production systems without explicit authorization. For DataWorks, draft SQL and permitted scheduling/dependency configuration may be prepared when authorized; never submit or publish production nodes automatically.
- Quality-gate workflows only run declared checks; release/publish/signing workflows are separate and must declare trigger, permissions, artifacts, owner and human authorization. Green CI is not release authorization.
- A handoff is durable only when the task record or PR contains owner, base/head, changed files, docs changed or justified as unnecessary, tests run with results, unresolved risks and next owner. An agent summary or green CI alone is not handoff evidence.
- For every workable checkpoint, persist current status, completed files/behavior, next step, latest check and result, unresolved inputs and known risks in the task record or PR. A checkpoint is workspace state, not a commit, green CI or conversation summary; if it is incomplete, report BLOCKED.

## Quality commands

Run python scripts/verify_project.py and the template contract tests for changes to this template. Run `python scripts/run_quality.py --base <verified-base-ref>` to select path-scoped checks from committed changes; omit `--base` to run every configured check. Fetch the base first and never treat an unresolved diff as an empty change set. Select additional checks based on the changed behavior; do not default to an unrelated full suite or claim unexecuted checks passed.

## Reusable workflows

Use the applicable Skill in .agents/skills/ for planning, implementation, review, pre-push verification, documentation, error handling, simplification, upgrade guidance or agent-governance checks. Skills describe task workflows; they do not define fixed model, editor or harness roles.
