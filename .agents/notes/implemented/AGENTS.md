# Implemented Agent Notes

Implemented Notes record decisions that have shipped and must remain aligned with current behavior.

- Update paths, symbols, defaults and mechanism facts in the owning Note when code changes them; do not rewrite the decision into a history log.
- A reversed decision requires a linked successor Note. Keep the old Note unless the documented consolidation process preserves its rationale, alternatives, consequences and verification.
- Archive only when the decision no longer guides current work but still has historical value. After archival, treat it as frozen history, not current authority.
- Follow the project-level lifecycle and format in `.agents/notes/README.md`; do not invent a second format or an unimplemented archive mechanism.
