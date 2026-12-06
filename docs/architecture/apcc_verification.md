# APCC verification workflow

Status: proposed design. Phase 01 establishes contracts and test requirements; cross-database equivalence has not been demonstrated.

APCC compiles a database-independent privacy contract into a supported dialect under a measured capability fingerprint. Its optimizer may choose only transformations already shown to preserve the contract's disclosure restrictions. Performance never overrides a missing security precondition.

## Contract contents

A contract pins its schema version, source and relation identities, approved SQL-subset version, resolved dependencies, verified actor/task policy context, record scope, permitted field uses, mask specifications, output schema, NULL/type semantics, result bounds, parameter type schema, capability requirements, key handles/versions, evidence references, expiry and validation provenance. It excludes credentials and sensitive parameter values. A contract ID is a hash of canonical sanitized structure; do not hash raw sensitive SQL literals into public identifiers.

## Compile and validate

1. Validate the contract and all dependency versions. Reject unresolved scope, unsupported syntax or capabilities.
2. Generate a protected AST; apply scope and masks. Produce PostgreSQL or MySQL parameterized SQL and a typed output description.
3. Run PHANTOM structural checks on dependencies, authorized uses and the protected output schema.
4. Execute synthetic fixture cases against each supported dialect in isolated test databases.
5. Compare outputs with an independent reference-policy evaluator. A Pandas differential evaluator adds a second execution path; it must not call the compiler or reuse its mask functions as its oracle.
6. Verify that fixture source data and schema are unchanged, then produce a versioned validation artifact identifying cases, versions, seeds, failures and accepted limitations.
7. Cache only successfully verified artifacts with their dependency graph. A missing or stale artifact denies execution for the affected shape.

## Equivalence rules

Compare typed canonical results: explicit column names and types, NULL markers, exact decimal values, normalized timestamps, approved Unicode semantics and the contract-defined HMAC representation. If order is not part of the contract, compare multisets with duplicate counts; never sort away meaningful order requirements. Differences in truncation, numeric precision, collation, NULL propagation or parameter coercion are failures until resolved. A merely equal row count is insufficient.

Source-data checks use SHA-256 over an unambiguous, versioned typed row encoding, length-delimited fields and a deterministic primary-key order under an isolated repeatable snapshot. Hash table identity, schema and row counts separately; record fixture generation seed and schema version. A concurrent workload requires snapshot coordination or an isolated fixture copy, otherwise checksum differences are inconclusive. Plain checksums are validation artifacts for synthetic data, not production PII fingerprints to publish in audit logs.

## Selective revalidation

Dependencies include schema, classification, relationship evidence, policy, task model, SQL subset/parser, mask semantics, compiler, driver, database capabilities and cryptographic key version. A change invalidates every reachable dependent contract, while unrelated contracts retain their evidence. Tests must demonstrate both complete invalidation and avoidance of needless revalidation. There is no TTL-only exception to a known invalidation.

Cross-database tests are development, release and change-triggered checks. Ordinary production queries execute once on their configured source, after validation gates. Any proposed shadow testing requires separate authorization, data minimization and load controls. Finite tests provide evidence for tested contracts; they are not a proof for all SQL or all leakage channels.
