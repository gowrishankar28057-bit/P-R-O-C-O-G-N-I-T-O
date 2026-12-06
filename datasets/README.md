# Synthetic banking dataset plan

Phase 02 will implement Python generators, PostgreSQL/MySQL schemas and independent truth.
No datasets or generators are implemented in Phase 01.

Use customers, accounts, complaints and transactions linked by synthetic foreign keys.
Generate a deterministic seed manifest and separate hand-reviewed column and row truth:
PII_HIGH, FINANCIAL_CONFIDENTIAL, both labels where appropriate, and unresolved/ambiguous
cases. Include misleading names, opaque column names, mixed-format values, rare PII,
NULL/empty/Unicode values, duplicates, skew and format/checksum failures.

Ground truth must not be produced by the detector being evaluated. Split tuning and
held-out evaluation by seed, template and schema variant. Never assume syntactically valid
identifiers are unused in the real world; keep fixtures explicitly synthetic, local and
non-contactable. Generated artifacts stay out of Git unless a tiny fixture is reviewed.

Source-data integrity tests will use fixed snapshots, stable row ordering and typed
canonical serialization with SHA-256 before/after read-only workloads. Concurrent writes
must be excluded or accounted for; a changing source cannot support an integrity claim.
