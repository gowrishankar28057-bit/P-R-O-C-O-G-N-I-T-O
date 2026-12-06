# DataSunrise, IBM Guardium and Immuta

Documentation review date: **2026-12-05**. This is a bounded review of public vendor documentation, not a product evaluation, penetration test or exhaustive feature inventory. Capabilities can depend on edition, release, connector, privileges and deployment mode. Absence of evidence in these sources is not evidence that a product lacks a capability.

## Status vocabulary and scope

- **Documented capability**: the reviewed source explicitly describes the capability within its stated scope.
- **Proposed in PROCOGNITO**: a planned design, not an implemented or validated result.
- **Product-dependent**: availability or semantics vary by product component, integration or deployment.
- **Not established from reviewed documentation**: this review cannot substantiate the specific capability; ask the vendor or review additional documentation.
- **Requires experimental validation**: an empirical claim needs controlled testing. All performance, accuracy, leakage resistance and interoperability comparisons have this status, even when a feature is documented.

DataSunrise is considered as its discovery, dynamic masking, firewall and monitoring suite. IBM Guardium is a family: Data Protection, Discover and Classify, and other Guardium offerings must not be treated as one automatically licensed or integrated feature. Immuta is considered through its documented discovery, policy and integration capabilities; versioned pages below are evidence for those versions, not a promise about every current deployment.

## Capability matrix

Each status is limited by the notes and sources below. “Cross-database support” means coverage of multiple systems; it does **not** mean independently verified equivalent masking semantics across PostgreSQL and MySQL.

| Comparison axis | DataSunrise | IBM Guardium | Immuta |
| --- | --- | --- | --- |
| Automated sensitivity discovery | Documented capability [D1] | Documented capability [G1, G2] | Documented capability [I1] |
| Metadata and sample-based classification | Documented capability [D1] | Product-dependent [G1, G2]; exact sampling/metadata combination needs version-specific confirmation | Documented capability [I1, I2]; sampling and identifier criteria are described |
| Classification optimization | Documented capability [D1]; bounded/incremental scan options | Not established from reviewed documentation for shared-predicate or detector-routing optimization | Documented capability [I1]; competitive filtering/scoring; PROCOGNITO-style invocation reduction unverified |
| Role-based masking | Documented capability [D2, D3]; user/group contextual rules | Product-dependent [G3]; response REDACT is documented, not a universal RBAC masking contract | Documented capability [I3]; group/attribute conditions |
| Task-based authorization | Product-dependent [D3]; session context is documented, verified business-task binding is not established | Not established from reviewed documentation for verified business-task binding | Documented capability [I3] for purpose conditions; externally verified task/case binding needs integration |
| Query dependency analysis | Not established from reviewed documentation for a complete SQL dependency contract; rewriting is documented [D4] | Not established from reviewed documentation for the proposed SQL dependency contract | Product-dependent [I4, I5]; table/column audit metadata and native enforcement do not establish full dependency analysis |
| Indirect leakage controls | Not established from reviewed documentation for inference resistance under arbitrary queries | Not established from reviewed documentation for inference resistance; response redaction has explicit limitations [G3] | Product-dependent [I2]; some privacy masking modes are described, not universal inference prevention |
| Cross-database support | Documented capability [D2]; PostgreSQL and MySQL are listed | Documented capability [G2]; heterogeneous platform coverage; exact connector controls must be checked | Documented capability [I4, I5]; multiple analytics integrations; PostgreSQL/MySQL equivalence is not established |
| Privacy contract verification | Not established from reviewed documentation for an independent cross-dialect reference evaluator | Not established from reviewed documentation for an independent cross-dialect reference evaluator | Not established from reviewed documentation for an independent cross-dialect reference evaluator |
| Source-data preservation | Documented capability [D2, D3] for dynamic masking; distinguish static masking | Product-dependent [G3]; REDACT modifies response packets; broader Guardium workflows differ | Documented capability [I2] for described dynamic masking; distinguish other workflows |
| Configuration drift handling | Not established from reviewed documentation for continuous security-boundary revalidation | Product-dependent [G2, G4]; vulnerability/hardening workflows are not proof of automatic drift recovery | Product-dependent [I3]; schema monitoring and new-column masking are documented, infrastructure drift recovery is not established |
| Audit provenance | Documented capability [D1, D5] for classified findings and activity context; cryptographic decision graph not established | Documented capability [G4] for audit workflows; proposed cryptographic decision graph not established | Documented capability [I3, I4] for policy/activity context; proposed cryptographic decision graph not established |
| Historical policy replay | Not established from reviewed documentation for re-evaluation using immutable historical inputs | Not established from reviewed documentation for re-evaluation using immutable historical inputs | Not established from reviewed documentation for re-evaluation using immutable historical inputs |
| Bypass prevention | Product-dependent [D3]; active protection requires inline traffic and external route/access controls | Product-dependent [G3]; inspection/firewall placement and database privileges matter | Product-dependent [I5]; protected-view integrations require revoking access to original datasets |

## Product-specific interpretation

**DataSunrise.** Discovery documentation explicitly describes metadata, selected values, layered detectors and configurable sampling/incremental scanning [D1]. This overlaps with parts of PAX-X and PRISM; PROCOGNITO cannot claim these broad ideas are unique. Dynamic masking preserves stored data [D2]. Inline firewall rules can use session context, while passive monitoring cannot enforce protection [D3]. Query rewriting and some response-side masking are documented [D4]; their existence does not establish complete lineage analysis or equivalence to APCC. Activity monitoring is a separate platform capability [D5].

**IBM Guardium.** Data Protection documents scheduled discovery/classification [G1] and monitoring/vulnerability functions [G2]. Discover and Classify is a separately documented offering [G5]. Data Protection's REDACT action is a constrained packet-level mechanism: IBM warns about broad expressions and patterns split across packets [G3]. It must not be equated with a complete database-independent masking compiler. Audit processes combine monitoring, reporting and compliance workflows [G4]; this does not substantiate Ed25519 checkpoints or historical reference-policy replay.

**Immuta.** Versioned documentation describes sample-based discovery and competitive identifier selection [I1]. Policies explicitly support group, attribute and purpose conditions, row/column/cell controls, schema monitoring and lockout behavior [I3]; purpose-aware access is therefore established prior art, not a PROCOGNITO-only innovation. Some privacy masking modes use transient samples, and described dynamic masking does not modify source records [I2]. Audit coverage and latency depend on integration [I4]. BigQuery's protected-view setup requires revoking access to originals [I5], illustrating why policy tooling alone cannot establish a mandatory security boundary.

## Sources reviewed

All links below were reviewed on **2026-12-05**. Official vendor documentation and product pages are used; product pages are vendor descriptions rather than independent benchmark evidence. IBM's Discover page was available through indexed documentation text; a direct extraction returned an access error. That narrower access is disclosed rather than presented as an exhaustive manual review.

| ID | Official source | What it supports |
| --- | --- | --- |
| D1 | [DataSunrise Sensitive Data Discovery and Classification](https://www.datasunrise.com/products/data-discovery-and-classification/) | Metadata/value samples, detectors, scan controls, classified findings |
| D2 | [DataSunrise Dynamic Data Masking](https://www.datasunrise.com/dynamic-data-masking/) | Dynamic protection, user context, source preservation, listed systems |
| D3 | [DataSunrise Data Protection and Enforcement](https://www.datasunrise.com/products/data-protection-and-enforcement/) | Inline firewall context, active versus passive modes, source preservation |
| D4 | [DataSunrise Dynamic Masking with Lua Scripts](https://www.datasunrise.com/guides/dynamic-masking-with-lua-scripts/) | Request rewriting versus response masking and database restrictions |
| D5 | [DataSunrise Products](https://www.datasunrise.com/products/) | Separation of discovery, monitoring, firewall and masking capabilities |
| G1 | [IBM Guardium Data Protection 12.x: Discover](https://www.ibm.com/docs/en/gdp/12.x?topic=discover) | Discovery/classification workflows and scheduling |
| G2 | [IBM Guardium Data Protection](https://www.ibm.com/products/guardium-data-protection) | Product scope, heterogeneous protection, monitoring and vulnerabilities |
| G3 | [IBM Guardium Data Protection 12.x: Extrusion actions](https://www.ibm.com/docs/en/gdp/12.x?topic=actions-extrusion) | REDACT behavior, prerequisites and packet limitations |
| G4 | [IBM Guardium 11.4: Building audit processes](https://www.ibm.com/docs/en/gdp/11.4.0?topic=audit-building-processes) | Audit workflow scope; version-specific evidence |
| G5 | [IBM Guardium Discover and Classify documentation index](https://www.ibm.com/support/pages/ibm-guardium-discover-and-classify-documentation) | Separate product/version scope and available guides |
| I1 | [Immuta 2024.3: How Competitive Criteria Analysis Works](https://documentation.immuta.com/2024.3/discover-your-data/data-discovery/reference-guides/sdd-scoring) | Sampling, qualification and scoring; version-specific evidence |
| I2 | [Immuta 2024.3: Data Processing, Encryption, and Masking Practices](https://documentation.immuta.com/2024.3/application-settings/reference-guides/data-processing) | Metadata-based policy decisions, temporary sampling, privacy masking semantics |
| I3 | [Immuta 2026.1: Data Policies Reference Guide](https://documentation.immuta.com/2026.1/governance/author-policies-for-data-access-control/authoring-policies-in-secure/data-policies/reference-guides/data-policies) | Purpose/group/attribute conditions, masking, lockout and schema monitoring |
| I4 | [Immuta 2026.1: Audit Dashboards Reference Guide](https://documentation.immuta.com/2026.1/governance/detect-your-activity/detection/detect-concept) | Policy/query audit scope and integration latency limitations |
| I5 | [Immuta SaaS: Google BigQuery integration](https://documentation.immuta.com/SaaS/configuration/integrations/google-bigquery) | Protected views, revoking original access and integration limitations |

## Implication for PROCOGNITO

The proposed differentiation is the **integration** of efficient deterministic discovery, task-bound query protection, independent PostgreSQL/MySQL privacy verification and explainable security auditing. Each is **Proposed in PROCOGNITO**. Whether their combination improves accuracy, cost, latency, explainability or resistance to a specified attack is **Requires experimental validation**. Existing enterprise platforms already cover overlapping discovery, contextual masking, heterogeneous systems and audit functions. Comparisons must use configured product versions, equivalent workloads and explicit threat models; no superiority claim is established by this review.
