# Documentation standards

Documentation is part of the product and must describe current behavior. Keep each fact in one authoritative location; other documents should link to its owner instead of copying the same rule.

## Document ownership

- **README:** project purpose, quick start and links to authoritative references.
- **AGENTS.md:** concise standing instructions needed during engineering work.
- **Architecture:** system context, boundaries, modules, ownership, data flow and runtime topology.
- **Development guide:** setup, development workflow and verification entry points.
- **Coding and testing standards:** reusable engineering rules and test strategy.
- **Package or module documentation:** local API, configuration, behavior, limitations and extension points.
- **Decision records:** why a durable decision was made, alternatives and consequences.
- **Compatibility reference:** current supported versions, compatibility guarantees and mixed-version behavior.
- **Upgrade guides:** exact user migration and rollback steps required when an externally visible contract changes.
- **API reference:** generated or source-derived contract details where possible.

## Writing rules

Describe current state in present tense. Separate required behavior from examples and recommendations. Name the actor, operation, condition and outcome. Explain units, defaults, ownership, failure behavior and compatibility when they affect use.

Keep comments and API documentation close to the code they describe. Comments explain non-obvious intent or invariants; they do not narrate implementation steps or repeat the code.

Avoid duplicate inventories of packages, commands, configuration or APIs when manifests, source code or generators are authoritative. Use links to lower-level owners rather than copying their implementation details.

## Maintenance

Update the owning documentation in the same change as the behavior or interface. Check links, examples, commands, diagrams and generated references. Mark examples as illustrative when they are not executable. Do not claim that an example or command was tested unless it was.

For major architecture or policy decisions, use docs/decisions/. For externally visible breaking changes, keep current compatibility semantics in docs/compatibility.md and provide a separate upgrade guide with exact migration, rollback or recovery steps. CHANGELOG.md records a concise historical release summary, not the authoritative migration procedure.

## Records and evidence

Reference documents and records have different owners. Reference documents describe current shipped behavior. Records — task ledgers, handoffs, verification logs and history logs — own ownership, status, decisions and evidence for a bounded task; they link to the reference that owns any behavior they mention instead of copying it.

- Keep a routing index navigational only: it points to each authoritative document and does not restate its content. Every fact has exactly one owning document.
- Write a record only for substantive change and only when the task permits it; a read-only task does not create or update records. Reuse an equivalent existing record rather than starting a parallel one.
- Update current-state references in place. Do not append successive contradictory snapshots. Retain earlier process only when it has lasting value; archive it and link to the archive from the record.
- Keep records traceable rather than exhaustive: state the result, the object or revision, the environment or scope, and what was not verified. Do not paste whole conversations or command output.
- Label facts, plans, proposals, confirmed decisions and open questions distinctly. A passing check is evidence only for the recorded revision and environment; a documented command or an earlier result is not current evidence or permission to run it.
