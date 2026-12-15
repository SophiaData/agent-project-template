# Agent Notes

Agent Notes record durable rationale, rejected alternatives, consequences and verification requirements that code, tests and current-state documentation cannot own. They are not task logs, migration runbooks or ordinary status updates.

## Path and lifecycle

Use `.agents/notes/{lifecycle}/{class}/YYYY-MM-DD-topic.md`. The default lifecycles are `proposed`, `implemented`, `rejected` and `archived`; the default classes are `feature`, `bug-fix`, `simplification`, `architecture`, `process` and `testing`. The project may add or remove classes only after updating this file and `.agents/notes/AGENTS.md` with the owner, format and verification method. Unknown lifecycle or class directories are not valid Notes.

- `proposed/`: a decision not yet shipped.
- `implemented/`: a shipped decision described in present tense.
- `rejected/`: a considered proposal retained with its rejection reason.
- `archived/`: an implemented Note that no longer guides current work but retains historical value; archived content is frozen.

Each active Note starts with a non-empty `# Agent Note: <title>`, a blank line and exactly one `Status: <lifecycle>` line whose value matches its directory. Every Note contains `## Problem` and `## Alternatives considered`; `implemented` Notes additionally use `## Decision` and `## Consequences`. A rejected status includes the reason on the Status line or in the required body. The repository currently uses a single Markdown file per Note; bilingual counterparts and sidecars are not implied. If a project enables them, document their owner and pairing check before creating them.

Before creating or changing a Note, search active Notes for an existing owner and complete or partial supersession. Update the existing owner for factual changes; create a linked successor for a reversed decision. Archive only a fully superseded implemented Note that retains historical value. No automatic registry, triplet seal or archive manifest is claimed by this template unless a project adds and verifies one explicitly.
