# Competitive analysis

The proposed differentiation is the integration of efficient deterministic discovery, task-bound query protection, independent PostgreSQL/MySQL privacy verification and explainable security auditing. The repository establishes an architecture for that integration; it does not establish superior security, accuracy or performance.

The public-documentation review is split by product scope:

- [Oracle Data Safe, Oracle Data Redaction, SQL Server Dynamic Data Masking and Snowflake Dynamic Data Masking](oracle_microsoft_snowflake.md), reviewed **2026-12-05**.
- [DataSunrise, IBM Guardium and Immuta](datasunrise_guardium_immuta.md), reviewed **2026-12-05**.
- [Primary research context](research_context.md), reviewed **2026-12-06**.

Each product analysis covers all fourteen axes below. Read its capability matrix together with its source register and scope notes. Individual masking features must be distinguished from discovery, governance, monitoring and infrastructure controls in their wider enterprise platforms. This is a source review, not an exhaustive product inventory or comparative benchmark. No feature-absence claim follows from missing public documentation.

## Status vocabulary

Use these exact descriptions when updating comparisons:

| Status | Meaning |
| --- | --- |
| Documented capability | A reviewed source explicitly describes the feature within its stated scope. |
| Proposed in PROCOGNITO | A design commitment; not an implemented or validated capability. |
| Product-dependent | Edition, version, connector, privileges, configuration or deployment affects behavior. |
| Not established from reviewed documentation | The reviewed material does not substantiate the specific claim. |
| Requires experimental validation | An empirical claim needs controlled measurement or adversarial testing. |

## PROCOGNITO proposals against the comparison axes

All proposal rows are design commitments. The measurement column describes future evidence, not existing results. Every performance, correctness or security benefit is **Requires experimental validation**.

| Comparison axis | PROCOGNITO proposal | Planned measurement | Status |
| --- | --- | --- | --- |
| Automated sensitivity discovery | PAX-X, SEC-X and PRISM produce a sensitivity catalogue. | Per-label precision, recall and F1 against synthetic ground truth; report unresolved columns. | Proposed in PROCOGNITO |
| Metadata and sample-based classification | Combine schema evidence with bounded deterministic samples; protect unresolved columns. | Rare-value recall, coverage and format/NULL variation tests; never interpret no match as proof of safety. | Proposed in PROCOGNITO |
| Classification optimization | Reuse predicates, fingerprints and metadata; route detectors selectively. | Detector invocations, rows scanned, I/O and latency against an exhaustive deterministic baseline. | Proposed in PROCOGNITO |
| Role-based masking | AEGIS selects VEIL redaction, partial masking or keyed HMAC-SHA256. | Policy matrix, NULL/type/Unicode cases and unauthorized disclosure tests. | Proposed in PROCOGNITO |
| Task-based authorization | Bind identity, role, approved task, record scope and policy version. | Expired, forged, missing and mismatched task/case contexts must deny access. | Proposed in PROCOGNITO |
| Query dependency analysis | SENTINEL resolves permitted AST dependencies and rejects unsupported SQL. | Alias, filter, join, ordering, aggregation and hidden-column adversarial cases. | Proposed in PROCOGNITO |
| Indirect leakage controls | PHANTOM checks permitted plans/outputs within an explicitly bounded threat model. | Protected-view equivalence and forbidden predicate/ordering/aggregate cases; record residual timing and auxiliary-information risks. | Proposed in PROCOGNITO |
| Cross-database support | APCC targets PostgreSQL and MySQL with capability-specific compilation. | Shared fixtures and canonicalized output comparison for supported contracts. | Proposed in PROCOGNITO |
| Privacy contract verification | Independently evaluate policy semantics, including Pandas differential verification. | Reference-versus-compiled outputs, generated counterexamples and selective invalidation coverage. | Proposed in PROCOGNITO |
| Source-data preservation | Discovery and runtime protection use read-only source operations. | Privilege inspection and canonical source SHA-256 checksums before/after controlled fixtures. | Proposed in PROCOGNITO |
| Configuration drift handling | LOCKDOWN invalidates affected trust/capability states and gates access. | Mutated grants, routes, TLS, schema and credentials; measure detection and safe recovery. | Proposed in PROCOGNITO |
| Audit provenance | EvidenceGraph links decisions to evidence/policy/query dependencies using privacy-safe events. | Event completeness, hash-chain mutation detection and Ed25519 checkpoint verification. | Proposed in PROCOGNITO |
| Historical policy replay | Retain versioned non-sensitive decision inputs and policy/evidence references. | Reproduce historical allow/deny/masking decisions; explicitly fail when required inputs are unavailable. | Proposed in PROCOGNITO |
| Bypass prevention | LOCKDOWN combines mandatory gateway routing, private networks and restricted accounts. | Direct-connect attempts, credential revocation and network-rule tests; privileged administrator/host compromise remains residual. | Proposed in PROCOGNITO |

## Rules for extending this review

Record exact source URLs, review dates, product versions and licensing/deployment scope. Keep vendor claims separate from independently measured evidence. Compare configured systems under equivalent datasets, query subsets, permissions and threat models before claiming an advantage. Verify current documentation again when choosing deployment versions. No comparative benchmark has been performed in Phase 01, and these reviews provide no novelty or patentability conclusion.
