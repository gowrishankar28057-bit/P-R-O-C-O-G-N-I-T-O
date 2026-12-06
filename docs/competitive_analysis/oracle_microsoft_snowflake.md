# Oracle, Microsoft and Snowflake: scoped capability review

Verified against public official documentation on **2026-12-05**. This is a documentation review, not a product evaluation or comparative benchmark. Editions, versions, licensing and configuration affect applicability. An undocumented item is an evidence gap, not evidence that a vendor lacks the capability.

The comparison target is PROCOGNITO's proposed PostgreSQL/MySQL gateway. Every PROCOGNITO capability below is **Proposed in PROCOGNITO** and **Requires experimental validation**. No feature or security advantage has been demonstrated in Phase 01.

## Status vocabulary

- **Documented capability**: an official source explicitly supports the scoped feature.
- **Proposed in PROCOGNITO**: design intent, without completed implementation evidence.
- **Product-dependent**: depends on the wider platform, integration, edition or deployment.
- **Not established from reviewed documentation**: the reviewed sources do not establish this specific property.
- **Requires experimental validation**: correctness, coverage or comparative benefit needs experiments.

## Oracle Data Safe

Data Safe is a broader Oracle database security service. Its nonproduction Data Masking replaces stored values and must not be described as the same feature as Oracle Data Redaction. Discovery uses data, names, comments and relationships; sample collection is optional and sensitive. [O1](https://docs.oracle.com/en-us/iaas/data-safe/doc/oracle-data-safe-overview.html), [O2](https://docs.oracle.com/en-us/iaas/data-safe/doc/data-discovery-overview.html)

| Comparison axis | Status and scoped finding |
| --- | --- |
| Automated sensitivity discovery | Documented capability — Data Discovery. [O2](https://docs.oracle.com/en-us/iaas/data-safe/doc/data-discovery-overview.html) |
| Metadata and sample-based classification | Documented capability — data/metadata patterns; optional samples. [O2](https://docs.oracle.com/en-us/iaas/data-safe/doc/data-discovery-overview.html) |
| Classification optimization | Not established from reviewed documentation — equivalent detector-reduction algorithm. |
| Role-based masking | Product-dependent — Data Safe masking is a nonproduction transformation. [O1](https://docs.oracle.com/en-us/iaas/data-safe/doc/oracle-data-safe-overview.html) |
| Task-based authorization | Not established from reviewed documentation — verified employee-task binding. |
| Query dependency analysis | Not established from reviewed documentation — equivalent pre-execution dependency guard. |
| Indirect leakage controls | Product-dependent — SQL Firewall allows statements/connections; not a general inference proof. [O1](https://docs.oracle.com/en-us/iaas/data-safe/doc/oracle-data-safe-overview.html) |
| Cross-database support | Product-dependent — Oracle database fleet; PostgreSQL/MySQL equivalence not established. [O1](https://docs.oracle.com/en-us/iaas/data-safe/doc/oracle-data-safe-overview.html) |
| Privacy contract verification | Not established from reviewed documentation — APCC-style differential evaluation. |
| Source-data preservation | Product-dependent — discovery/auditing differ from stored-data masking. [O1](https://docs.oracle.com/en-us/iaas/data-safe/doc/oracle-data-safe-overview.html) |
| Configuration drift handling | Documented capability — assessments, baselines and assessment history; automated recovery unverified. [O1](https://docs.oracle.com/en-us/iaas/data-safe/doc/oracle-data-safe-overview.html) |
| Audit provenance | Documented capability — centralized activity audits and policy management; EvidenceGraph equivalence unverified. [O1](https://docs.oracle.com/en-us/iaas/data-safe/doc/oracle-data-safe-overview.html) |
| Historical policy replay | Not established from reviewed documentation — deterministic historical decision replay. |
| Bypass prevention | Product-dependent — SQL Firewall connection controls require suitable target/configuration. [O1](https://docs.oracle.com/en-us/iaas/data-safe/doc/oracle-data-safe-overview.html) |

## Oracle Data Redaction

Data Redaction modifies returned results while leaving stored values unchanged. Oracle explicitly warns that inference through adversarial ad hoc queries is outside this feature's intended protection. Wider Oracle controls must be evaluated separately. [O3](https://docs.oracle.com/en/database/oracle/oracle-database/26/dbred/introduction-to-oracle-data-redaction.html), [O4](https://docs.oracle.com/en/database/oracle/oracle-database/26/dbred/oracle-data-redaction-general-security-guidelines.html)

| Comparison axis | Status and scoped finding |
| --- | --- |
| Automated sensitivity discovery | Product-dependent — evaluate Data Safe separately. [O2](https://docs.oracle.com/en-us/iaas/data-safe/doc/data-discovery-overview.html) |
| Metadata and sample-based classification | Product-dependent — separate discovery feature. [O2](https://docs.oracle.com/en-us/iaas/data-safe/doc/data-discovery-overview.html) |
| Classification optimization | Not established from reviewed documentation. |
| Role-based masking | Product-dependent — redact returned values under configured database policy; exact role mapping needs policy review. [O3](https://docs.oracle.com/en/database/oracle/oracle-database/26/dbred/introduction-to-oracle-data-redaction.html) |
| Task-based authorization | Not established from reviewed documentation — externally verified task context. |
| Query dependency analysis | Not established from reviewed documentation — equivalent gateway restriction model. |
| Indirect leakage controls | Product-dependent — documented inference limitation; complementary controls needed. [O4](https://docs.oracle.com/en/database/oracle/oracle-database/26/dbred/oracle-data-redaction-general-security-guidelines.html) |
| Cross-database support | Product-dependent — Oracle feature; PostgreSQL/MySQL compilation not established. [O3](https://docs.oracle.com/en/database/oracle/oracle-database/26/dbred/introduction-to-oracle-data-redaction.html) |
| Privacy contract verification | Not established from reviewed documentation. |
| Source-data preservation | Documented capability — redaction leaves stored data unchanged. [O3](https://docs.oracle.com/en/database/oracle/oracle-database/26/dbred/introduction-to-oracle-data-redaction.html) |
| Configuration drift handling | Product-dependent — evaluate wider management controls. |
| Audit provenance | Product-dependent — database/platform auditing requires separate evaluation. |
| Historical policy replay | Not established from reviewed documentation. |
| Bypass prevention | Product-dependent — privileged access and inference remain deployment concerns. [O4](https://docs.oracle.com/en/database/oracle/oracle-database/26/dbred/oracle-data-redaction-general-security-guidelines.html) |

## Microsoft SQL Server Dynamic Data Masking

DDM protects query results according to privileges without changing stored data. SQL Data Discovery and Classification is separate; its documented SSMS recommendations use column names only. Microsoft documents inference attacks and recommends complementary permissions and auditing. Azure SQL and Microsoft Purview capabilities must not be silently attributed to SQL Server DDM. [M1](https://learn.microsoft.com/en-us/sql/relational-databases/security/dynamic-data-masking?view=sql-server-ver17), [M2](https://learn.microsoft.com/en-us/sql/relational-databases/security/sql-data-discovery-and-classification?view=sql-server-ver17)

| Comparison axis | Status and scoped finding |
| --- | --- |
| Automated sensitivity discovery | Product-dependent — separate Data Discovery and Classification. [M2](https://learn.microsoft.com/en-us/sql/relational-databases/security/sql-data-discovery-and-classification?view=sql-server-ver17) |
| Metadata and sample-based classification | Product-dependent — reviewed SSMS recommendation workflow uses names only; sample-based coverage unestablished. [M2](https://learn.microsoft.com/en-us/sql/relational-databases/security/sql-data-discovery-and-classification?view=sql-server-ver17) |
| Classification optimization | Not established from reviewed documentation. |
| Role-based masking | Documented capability — privilege/UNMASK-based disclosure. [M1](https://learn.microsoft.com/en-us/sql/relational-databases/security/dynamic-data-masking?view=sql-server-ver17) |
| Task-based authorization | Not established from reviewed documentation — verified task-bound permission. |
| Query dependency analysis | Not established from reviewed documentation — equivalent AST guard. |
| Indirect leakage controls | Product-dependent — DDM alone does not address documented ad hoc inference. [M1](https://learn.microsoft.com/en-us/sql/relational-databases/security/dynamic-data-masking?view=sql-server-ver17) |
| Cross-database support | Product-dependent — Microsoft SQL family; PostgreSQL/MySQL portability unestablished. [M1](https://learn.microsoft.com/en-us/sql/relational-databases/security/dynamic-data-masking?view=sql-server-ver17) |
| Privacy contract verification | Not established from reviewed documentation. |
| Source-data preservation | Documented capability — underlying values unchanged. [M1](https://learn.microsoft.com/en-us/sql/relational-databases/security/dynamic-data-masking?view=sql-server-ver17) |
| Configuration drift handling | Product-dependent — wider security administration. |
| Audit provenance | Product-dependent — auditing complements DDM; evidence-linked decision provenance unestablished. [M1](https://learn.microsoft.com/en-us/sql/relational-databases/security/dynamic-data-masking?view=sql-server-ver17) |
| Historical policy replay | Not established from reviewed documentation. |
| Bypass prevention | Product-dependent — manage privileged permissions; direct access/inference requires broader controls. [M1](https://learn.microsoft.com/en-us/sql/relational-databases/security/dynamic-data-masking?view=sql-server-ver17) |

## Snowflake Dynamic Data Masking

Snowflake applies role/context-sensitive masking at query time, including column occurrences throughout a query. Classification, tags, Access History and other policy families are wider Horizon/platform capabilities, not all intrinsic to DDM. Edition requirements apply. [S1](https://docs.snowflake.com/en/user-guide/security-column-ddm-intro), [S2](https://docs.snowflake.com/en/user-guide/classify-intro), [S3](https://docs.snowflake.com/en/user-guide/tag-based-masking-policies)

| Comparison axis | Status and scoped finding |
| --- | --- |
| Automated sensitivity discovery | Product-dependent — separate sensitive data classification. [S2](https://docs.snowflake.com/en/user-guide/classify-intro) |
| Metadata and sample-based classification | Not established from reviewed documentation — exact combined strategy needs deeper classifier review. |
| Classification optimization | Not established from reviewed documentation — equivalent deterministic detector routing. |
| Role-based masking | Documented capability — role hierarchy and execution context. [S1](https://docs.snowflake.com/en/user-guide/security-column-ddm-intro) |
| Task-based authorization | Product-dependent — custom entitlements; verified employee-task lifecycle unestablished. [S1](https://docs.snowflake.com/en/user-guide/security-column-ddm-intro) |
| Query dependency analysis | Product-dependent — masking applies wherever columns occur; Access History provides lineage, with documented scope. [S1](https://docs.snowflake.com/en/user-guide/security-column-ddm-intro), [S4](https://docs.snowflake.com/en/user-guide/access-history) |
| Indirect leakage controls | Requires experimental validation — assess policy semantics and wider controls against explicit attacks. |
| Cross-database support | Product-dependent — Snowflake databases/schemas; external PostgreSQL/MySQL enforcement unestablished. [S1](https://docs.snowflake.com/en/user-guide/security-column-ddm-intro) |
| Privacy contract verification | Not established from reviewed documentation — independent cross-engine reference evaluation. |
| Source-data preservation | Documented capability — query-time column masking. [S1](https://docs.snowflake.com/en/user-guide/security-column-ddm-intro) |
| Configuration drift handling | Product-dependent — policy-reference inventories support inspection; automatic recovery unestablished. [S1](https://docs.snowflake.com/en/user-guide/security-column-ddm-intro) |
| Audit provenance | Documented capability — accessed objects, column lineage and referenced policies, subject to recorded limitations. [S4](https://docs.snowflake.com/en/user-guide/access-history) |
| Historical policy replay | Not established from reviewed documentation — history alone does not establish decision replay. |
| Bypass prevention | Product-dependent — policy ownership/administrative privileges and deployment configuration. [S1](https://docs.snowflake.com/en/user-guide/security-column-ddm-intro) |

## Interpretation and follow-up

PROCOGNITO's proposed differentiation is an integrated, measurable combination of deterministic discovery optimization, verified task context, restricted SQL, PostgreSQL/MySQL contract compilation and evidence-linked auditing. The sources establish substantial existing vendor capabilities; they do not establish PROCOGNITO novelty, superiority or equivalent coverage.

Before a comparative claim, fix product editions and configurations, expand unknown cells with vendor guidance, run identical synthetic workloads, and publish correctness and cost results. Inference limitations motivate PROCOGNITO's restrictions but do not demonstrate that those restrictions succeed. A literature review and experiments remain required for formal research or novelty claims.

All linked sources above were reviewed on **2026-12-05**. No vendor deployment, paid evaluation or production experiment was performed.
