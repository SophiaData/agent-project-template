# Agent Notes governance

- Agent Notes own durable rationale, alternatives, consequences and verification requirements; they do not own task status, run logs or ordinary operating steps.
- Use the lifecycle and class sets documented in `.agents/notes/README.md`. Unknown lifecycle or class paths are invalid until the README and this file are updated together with an owner, format and verification method.
- Each active Note has a non-empty title, exactly one `Status:` matching its lifecycle, `## Problem` and `## Alternatives considered`; implemented Notes also record the shipped `## Decision` and `## Consequences`.
- Search active Notes before creating or updating one. Preserve one current owner, link partial supersession, and create a successor rather than rewriting a reversed decision.
- Archive only fully superseded implemented Notes with historical value. Archived content is frozen; this baseline does not claim an automatic archive seal, triplet verifier or manifest unless one is separately documented and tested.
- When changing Notes, run the repository governance verifier and inspect the complete diff. If bilingual counterparts or sidecars are enabled later, add their pairing owner and verifier before creating them.
