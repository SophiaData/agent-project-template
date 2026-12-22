# Documentation instructions

These instructions supplement the repository-wide [AGENTS.md](../AGENTS.md) and apply to every file under docs/. Read docs/documentation.md for the full documentation standard and use the document's owning tier for each fact.

- Keep documentation aligned with current shipped behavior. Put historical rationale in decision records or postmortems, not in current-state references.
- Give each fact one authoritative home. Link to the owner instead of copying API details, package inventories, command lists or lower-level procedures.
- Generated references must declare their source, generator, no-manual-edit boundary and freshness check; do not copy generated output into hand-maintained documents.
- Architecture documents describe system context, boundaries, ownership and data flow. Module references describe their own contracts. Decision records explain durable rationale. Upgrade guides describe exact user migration steps.
- Keep tutorials sequential and references organized for lookup. Do not mix a long tutorial and exhaustive reference into one undifferentiated page.
- Preserve ownership, failure behavior, timing, units, defaults, security and compatibility details when editing prose or examples.
- Defensive patterns must describe a concrete trigger, required invariant, failure prevented, observable evidence, boundary/exception and contrasting incorrect/correct examples. Keep applicability narrow; do not turn a local defect into a universal rule.
- Verify relative links, commands, code examples and generated references. Never claim an example or check was executed unless it was.
- Instruction hierarchy and Skill ownership are defined in [agent-governance.md](agent-governance.md); Agent Note lifecycle and ownership are defined in `.agents/notes/README.md`; do not duplicate those rules in general documentation guidance.
- Update the owning document in the same change as the code, API, configuration or data contract it describes. If no documentation changes, record the concrete `No update required` reason in the task or PR.
- Keep reference documents and records separate: references own current behavior, while task ledgers, handoffs and evidence logs own status and proof for a bounded task. Link to the owning reference instead of copying it into a record.
