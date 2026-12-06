# Scientific validation methodology

Status: plan, not measured product results. Phase 01 tests only the diagnostic scaffold
and shared defaults. EO1–EO4 require the following independent evidence in later phases.

## Synthetic truth and experimental controls

Phase 02 will implement seeded Python banking generators for customers, accounts,
transactions and complaints, with foreign-key relationships and independent ground truth.
Truth labels include PII_HIGH, FINANCIAL_CONFIDENTIAL, overlapping labels and explicitly
ambiguous fields. Include misleading/opaque column names, all-NULL and empty columns,
rare PII mixed into otherwise ordinary values, duplicates, skew, Unicode, formatting
variations, valid/invalid checksums and relational hints. No imported customer data.

Truth must be authored/reviewed independently of the detector. Partition tuning and
held-out evaluation by schema template, format variation and generator seed; changing rules
after observing held-out failures requires a new held-out set. Version manifests record
generator, truth, rules, policy, dialect, schema and environment. Reproducibility is conditional
on those versions and a stable source snapshot, not a seed alone.

## Classification and discovery (EO1)

Evaluate each sensitivity label independently as a multilabel problem. Precision is
TP/(TP+FP); recall is TP/(TP+FN); F1 is their harmonic mean. Report counts and denominators,
per-class results, macro/micro averages and support. A zero denominator is undefined and
must be reported explicitly rather than replaced with a favorable score.

Publish both decided-only results and full-population coverage/abstention results.
Unresolved sensitive columns count as undetected for detection recall while remaining
protected for disclosure tests. Never improve apparent accuracy by silently excluding
unresolved fields or rare-positive schemas. Report false negatives by name/format/rarity,
sample coverage, missed rare observations and deterministic rerun agreement.

Compare routed/shared-predicate detection with an exhaustive deterministic detector baseline
using identical samples and rule versions. Measure detector invocations and shared predicate
computations separately. Required agreement must be tested with seeded routing mistakes;
fewer calls do not establish improvement if coverage or detection quality is reduced.

PAX-X measurements include metadata retrieval wall time, round trips, rows/bytes scanned,
source I/O counters, pool occupancy, cancellations and partial coverage. Compare serial,
batched and incremental acquisition on identical snapshots with the same load/coverage limits.

## Authorization, masking and leakage (EO2)

Create an independent role × task × record × field-use truth matrix. Test verified and
forged identity, role escalation, expired/forged task grants, wrong-customer records,
deny precedence, missing/stale policy and revocation/check-use races.

Use independently specified expected outputs for full redaction, partial masks and
domain-separated HMAC-SHA256. Include NULL, empty/short strings, Unicode/code-point
boundaries, exact decimals, timestamps, malformed inputs, type mismatches and key rotation.
Published cryptographic vectors validate primitives; they do not validate key custody.

SQL tests must cover every allowed AST node and every rejected class in select-v0 for both
dialects. Include wildcard/alias confusion, comments, multiple statements, catalog/file/
network functions, unexpected casts, subqueries, joins, sorts, aggregates and unauthorized
predicate use. Unsupported constructs must reject before source dispatch. Future extensions
need independent lineage, use-authorization and leakage cases before acceptance.

Seed raw-value canaries and deliberate compiler/output-validator mutations in synthetic
fixtures. A test must detect the seeded violation; string searching alone is not a general
production leakage oracle. Repeated-query, timing, cardinality, auxiliary-knowledge and
frequency leakage remain scoped risks. No finite corpus establishes universal noninterference.

## Cross-database verification and source preservation (EO3)

Run accepted privacy contracts against real PostgreSQL and MySQL fixtures and an independent
reference-policy evaluator. A separately implemented Pandas evaluator is an additional check.
The oracles must not call compiler/rewrite functions or derive their expected labels from PRISM.
Mutation tests should show that the reference detects incorrect scope, masks and NULL behavior.

Compare typed schemas and outputs: exact decimals, explicit NULL markers, binary/text encoding,
approved Unicode/timezone behavior, duplicates and order requirements. Compare multisets when
order is unspecified; a row count or lossy float conversion cannot establish equivalence.
Fingerprint relevant server/version/collation/function/session/driver capabilities.

Use isolated stable snapshots for source-data SHA-256 checks before and after workloads.
Serialize deterministic primary-key-ordered rows with versioned type tags and length-delimited
fields; include table identity/schema/row count in the manifest. Check data and schema, and
verify operational accounts cannot write. Concurrent legitimate writes make naive comparisons
inconclusive. Do not persist/publish production PII-derived checksums as audit evidence.

Test selective invalidation against an exhaustive dependency traversal oracle: every affected
contract must be invalidated and unrelated contracts should avoid unnecessary work. Exercise
schema, data freshness, classification, policy, parser, compiler, capability, driver and key
changes. Revalidation is offline/change-triggered; ordinary queries execute once on their source.

## Audit, integrity and infrastructure (EO4 and LOCKDOWN)

Reconcile request lifecycle IDs across attempt, authorization/denial, source dispatch,
execution outcome, masking/output validation and release authorization. Audit intent must
precede dispatch; durable release evidence must precede output. Fault injection covers
crashes and storage failures at every boundary. Distinguish release authorization,
transmission completion and client receipt; an uncertain delivery outcome remains unknown.
Use idempotent identifiers and do not fabricate a terminal event after a crash.

Inspect allowlisted events and telemetry for raw PII, sensitive query literals, credentials,
keys and unmasked responses. Test historical decision replay against retained immutable
versions without recreating sensitive source data.

Modify, insert, delete, reorder, duplicate and fork chained audit events. Test invalid
signatures, key substitution/rotation and suffix truncation relative to externally retained
Ed25519 checkpoints. Test independent anchor custody and acknowledge the unanchored suffix.
Integrity does not establish that an event was originally truthful or complete.

From each actor/network position, attempt direct database access, privilege escalation,
expired/revoked service credentials and TLS identity failures. Change firewall rules,
grants, capabilities and audit/Vault availability; assert affected execution closes, stale
pools/contracts are invalidated and recovery requires revalidation. Measure drift-detection,
revocation and recovery delay under in-flight workloads. Real topology tests are required;
a mocked connector or Compose declaration cannot establish bypass prevention.

## Evidence and acceptance

Record exact commands, exit status, versions, seeds, fixture/truth IDs, expected/observed
counts, failures, unsupported cases and raw non-sensitive measurements. Distinguish passed,
failed, skipped, unavailable and unimplemented. Empty suites provide no acceptance evidence.
Required no-disclosure cases must have no observed unauthorized release in the declared
corpus; this acceptance condition is not a measured result or a universal zero-risk claim.

Phase acceptance follows ROADMAP and blocks on invariant violations. Product benchmarks
and statistical uncertainty follow [the benchmark plan](benchmarks.md). Actual foundation
results are in [the Phase 01 report](phase01_report.md).
