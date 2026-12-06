# Architectural decision records

Status: accepted foundation decisions; implementation and empirical validation remain future work. Changes require a new or superseding decision, associated threat-model review and updated acceptance criteria.

| ID | Decision and rationale | Alternatives rejected or deferred | Consequence |
|---|---|---|---|
| ADR-001 | One modular Python src-layout application with clear contracts | Independent microservices for every engine | Lower operational complexity; security boundaries still require process/network controls |
| ADR-002 | Deterministic PRISM rules and explicit uncertainty | Probabilistic classification models and treating absent sample matches as nonsensitive | Reproducible evidence; rare data requires coverage-aware validation |
| ADR-003 | Versioned fail-closed SQL allowlist beginning with single-table SELECT | Arbitrary SQL support and regex-based SQL rewriting | Smaller initial feature set; extensions require new verification evidence |
| ADR-004 | Role, approved task and record scope jointly authorize disclosure | Role-only masking | More policy context and lifecycle integration; caller task strings are insufficient |
| ADR-005 | Database-side masks when semantics and key boundary are validated | Unconditional raw result retrieval; unkeyed hashes as pseudonymization | Unsupported contracts deny until an approved execution mode exists |
| ADR-006 | Portable privacy contracts and independent offline/change-triggered differential testing | Duplicate execution of every production query | Reusable evidence with dependency invalidation; finite test coverage is explicit |
| ADR-007 | SEC-X persists sanitized evidence and coverage | Persistent raw sample stores | Less exposure; reclassification may need bounded reacquisition |
| ADR-008 | Append-only events, hash chains and externally anchored Ed25519 checkpoints | Blockchain or a hash chain without trusted anchors | Tamper evidence rather than claims of tamper-proof storage |
| ADR-009 | Private database network and restricted service identities | Public database ports or shared administrator accounts | Mandatory gateway needs enforceable infrastructure, not just an API convention |
| ADR-010 | PostgreSQL and MySQL first; adapters contain dialect differences | SQLite/Firebase or many databases before verification | Defined compatibility scope and independent database fixtures |
| ADR-011 | Frontend framework remains undecided; preserve the owner's pre-existing upstream MIT license and repository history | Implicit UI stack, replacing the existing license or discarding useful upstream work | No new license is selected; the existing owner decision is retained while backend foundation proceeds independently |
| ADR-012 | Minimal installed dependencies, optional future capabilities | Adding the whole proposed stack as if integrated | Compatibility checks occur before actual adoption |

## Change procedure

Record the trigger, affected contracts, rejected alternatives, threat implications, migration/rollback plan and required evidence. A change to component names or responsibilities is an architecture change, not a routine refactor. Update README status, roadmap, interface docs and tests in the same reviewed change. No phase is complete solely because files exist or tests unrelated to its acceptance criteria pass.
