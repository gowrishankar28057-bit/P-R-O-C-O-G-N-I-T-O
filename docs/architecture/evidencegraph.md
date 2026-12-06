# EvidenceGraph data model

Status: proposed event and relationship model; no event store is implemented in Phase 01. A relational representation with explicit edges is sufficient initially; a new graph database is not required.

## Nodes and edges

| Node | Sanitized contents | Important relationships |
|---|---|---|
| Source/schema version | Opaque ID, dialect, schema fingerprint and capability version | Contains versioned column identities |
| Column classification | Column ID, label set, state, rule version, coverage reference | Supported by evidence; derived from schema/relationship version |
| Evidence | Rule/predicate identifiers, counts, coverage, detector and provenance versions | Supports classification; invalidates dependents |
| Policy/task version | Immutable approved artifact reference and hash, role/task/scoping rules | Authorizes decision; supersedes prior version |
| Access decision | Request ID, pseudonymous actor reference, task, effect, reason codes, versions | Evaluated under policy; depends on columns |
| Query shape/contract | Canonical AST shape ID, parameter types, dependencies, output schema ID | Compiled under capability fingerprint; validated by artifact |
| Mask activity | Column ID, mode, key version handle if relevant, outcome | Implements decision; applies contract |
| Audit checkpoint | Sequence range, chain head, signature metadata and external anchor reference | Anchors ordered events |

Actor references are controlled identifiers, not employee names or emails. Relationship edges reference IDs and versions, not raw schema dumps or customer record values. Sensitivity can attach to metadata itself; table and column names may be revealing and require an approved mapping boundary.

## Event lifecycle

Planned events cover discovery start/completion/failure, evidence/classification changes, policy activation/revocation, access denial/approval, contract validation/invalidation, execution start/completion/failure, mask modes applied, output release, drift detection/recovery, credential/session revocation, and checkpoint publication. Exact event names belong to the versioned schema implemented in Phase 07.

Reserve a durable sanitized execution-intent event before database dispatch. Persist outcome and masking events before releasing protected output. A crash may leave an intent with unknown outcome; recovery records this uncertainty rather than inventing success. The boundary between network delivery and durable audit cannot promise exactly-once client receipt; request IDs and explicit lifecycle states support reconciliation.

## Data minimization and replay

Events never contain raw PII, sample rows, literal SQL, bound parameters, DSNs, credentials, secret key material or unmasked responses. Counts, timestamps, reasons and object IDs can still be sensitive operational metadata, so access and retention require policy. General SQL redaction is not trusted as the sole protection: audit payloads are built from an allowlisted schema.

Historical replay uses retained immutable policy and rule artifacts, context references and sanitized dependency snapshots to reproduce recorded decision logic. If a required artifact expired or was deleted, replay reports incomplete evidence. It does not reconstruct historical database rows or prove that a historical response was correct merely because a decision can be replayed.
