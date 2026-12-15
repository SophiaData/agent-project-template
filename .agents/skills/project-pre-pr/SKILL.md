---
name: project-pre-pr
description: Use before opening or updating a pull request to verify scope, quality evidence, defensive-pattern applicability, negative controls, documentation, compatibility and release boundaries.
---

# Pre-push and PR checks

1. Confirm the branch and compare the complete diff with the intended base.
2. Check for unrelated files, credentials, local configuration and generated-file drift.
3. Identify applicable rules in docs/defensive-patterns/ and verify the implementation and PR evidence against their triggers and invariants.
4. Build a handoff record: owner, base/head, changed files, documentation impact or a concrete no-update reason, tests executed with results, unresolved risks and next owner.
5. Run python scripts/verify_project.py and the template contract tests when changing this template.
6. When module dependencies change, verify docs/architecture.md records the permitted direction and run the configured architecture check. For each new or changed automated guard, run its negative-control test and confirm the intended violation is rejected for the expected reason.
7. Fetch and verify the live PR base. Run `python scripts/run_quality.py --base <verified-base-ref>` for committed branch changes; omit `--base` to run all configured checks or when validating uncommitted work. If the diff cannot be resolved, stop and fix the base rather than treating the scope as empty.
8. Inspect the selected and skipped checks, command output and CI evidence. Confirm that a source change selected at least one test check. Record PASS, FAIL, NOT RUN or BLOCKED accurately; rerun evidence invalidated by later code or dependency changes.
9. When AGENTS.md, CLAUDE.md or Skills change, run the agent-governance Skill or equivalent verifier path and inspect the registry and instruction hierarchy.
10. Check tests, documentation, decision records, compatibility and upgrade guidance.
11. Complete the PR template with scope, documentation impact, handoff, risks and exact evidence.
12. Do not merge, deploy, release, publish or submit production changes without separate authorization.
