# Template changelog

## 2.8.0 — 2026-12-22

- Add a documentation-records standard: current-state references own behavior; task ledgers, handoffs and evidence logs own status and proof for a bounded task.
- Require records to be written only for substantive change, to link to the owning reference instead of copying it, and to label facts, plans, proposals, decisions and open questions distinctly.
- Scope any passing check to its recorded revision and environment; a documented command or an earlier result is not current evidence.
- Require the documentation standard's owning sections in scripts/verify_project.py, with a negative-control test for a missing Records and evidence section.
- Preserve project-policy.json schema 2 and existing quality-check behavior.

## 2.7.0 — 2026-12-15

- Add a project-local Agent Notes lifecycle with explicit ownership, minimal canonical format, supersession and archive boundaries.
- Add documentation-impact, checkpoint/handoff and release-boundary expectations to the repository and PR workflows.
- Add negative-control validation for Agent Note title, status, section ordering and lifecycle/class paths.
- Record the DeepSeek Harness governance benchmark and keep runtime, organization policy and host-specific mechanisms out of the generic template.

## 2.6.0 — 2026-11-18

- Add a deterministic project instruction-chain inspector with shared, DSH, Codex and Claude Code file-selection profiles.
- Show root-to-target scopes, local overlays, per-directory duplicates and host-specific overrides without pretending to inject prompts into Agent runtimes.
- Add repository instruction-source audit checks and negative-control tests for path traversal, symlinks and unreadable files.
- Ignore local instruction overlays in Git; document explicit runtime-validation limits and migration guidance.
- Preserve project-policy.json schema 2, model neutrality and manual delivery boundaries.

## 2.5.0 — 2026-11-18

- Add executable instruction-governance checks for root AGENTS.md, CLAUDE.md compatibility entry points and project Skill ownership.
- Discover Skills dynamically from .agents/skills instead of maintaining a hard-coded verifier allowlist.
- Add a canonical Skill registry and a project-agent-governance workflow.
- Reject orphan Skill directories, malformed metadata, registry drift and fixed model-role assignments.
- Document broad-to-specific instruction hierarchy and keep tool compatibility files as thin entry points.
- Preserve project-policy.json schema 2 and existing quality-check behavior.

## 2.4.0 — 2026-11-18

- Add an architecture quality-check category for stack-native module dependency and layer-boundary guards.
- Add a defensive pattern requiring permitted dependency direction, acyclic module graphs by default and public interfaces across package boundaries.
- Extend architecture documentation with allowed/forbidden dependency rules, ownership and enforcement guidance.
- Add optional examples for Python, TypeScript, Java and data-engineering projects without imposing a parser or tool dependency.
- Require forbidden-dependency negative controls for new or changed architecture guards; architecture checks do not replace the required test category.
- Preserve project-policy.json schema 2 and all existing quality-check categories.

## 2.3.0 — 2026-11-18

- Add optional relative path-glob selectors to V2 quality-check entries without changing the policy schema.
- Add Git-diff-aware quality selection; checks without selectors continue to run unconditionally.
- Fail closed when the requested base diff cannot be resolved or changed application source selects no test check.
- Preserve both old and new paths for renames and add contract tests for path matching, Git diff handling and selection failures.
- Fetch full Git history in CI and select checks from the pull-request base or push-before commit.

## 2.2.0 — 2026-11-18

- Add a defensive-pattern catalog for shared state, asynchronous correctness, resource allocation, quiescent cleanup, retries, outcome reporting, trust boundaries and performance evidence.
- Add data-engineering patterns for grain, join cardinality, time semantics, idempotent processing, delivery guarantees and schema evolution.
- Require negative-control tests for new automated guards and add structural validation for defensive-pattern documents.
- Update implementation, review and pre-PR workflows to identify applicable patterns without applying unrelated rules mechanically.
- Clarify that the generic quality runner cannot prove a configured test command discovered or executed meaningful tests; require framework-specific fail-on-empty behavior or a project-owned discovery check.
- Keep project-policy.json schema 2 and existing argv-based quality checks compatible.

## 2.1.0 — 2026-11-17

- Reframe the template as a stack-neutral engineering standards baseline.
- Add common coding, testing, error-handling, documentation, compatibility and Git standards.
- Add technology profiles for Python, TypeScript, Java and SQL/data engineering.
- Add decision-record guidance and reusable Skills for review, pre-push checks, documentation, errors, simplification and upgrades.
- Strengthen the root AGENTS.md as a concise cross-tool engineering entry point; remove model-role framing from the PR workflow.
- Keep project-policy.json schema 2 and the existing argv-based quality runner compatible.

## 2.0.0 — 2026-11-17

- Introduce an explicit versioned project policy with typed quality checks.
- Require at least one declared test check once application code exists.
- Validate architecture/Skill links and baseline release boundaries.
- Add project metadata configuration and technology-specific CI runtime setup.
- Add regression tests for governance, failure states, and source detection.
- Document safe manual upgrades and the central template source policy.

## 1.0.0 — 2026-11-17

- Initial shared Agent instructions, four Skills and minimal Python CI.
