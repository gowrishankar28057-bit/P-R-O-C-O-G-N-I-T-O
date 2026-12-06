# System workflows

These diagrams describe the target design. See README for implementation status.

## Sensitivity discovery

~~~mermaid
flowchart LR
  DB[("Source: read-only access")] --> M["PAX-X metadata and statistics"]
  M --> S["Adaptive deterministic bounded sampling"]
  S --> E["Transient shared predicates and validators"]
  M --> C["SEC-X structure, versions and coverage"]
  E --> P["PRISM routed detectors and relational evidence"]
  C <--> P
  P --> T["PII_HIGH / FINANCIAL_CONFIDENTIAL"]
  P --> U["UNRESOLVED: continue protection"]
  T --> C
  U --> C
  E --> D["Discard raw samples; never persist"]
  Change["Schema, data or rule change"] --> I["Dependency-aware invalidation"]
  I --> M
~~~

## Runtime query enforcement

~~~mermaid
flowchart TD
  R["Request and verified identity"] --> L["LOCKDOWN session and security-state checks"]
  L --> A["AEGIS role, task and record scope"]
  A --> S["SENTINEL dialect AST, lineage and allowed uses"]
  C["SEC-X classification and policy versions"] --> S
  S --> P["APCC validated contract and capability-bound plan"]
  P --> V["VEIL protected SQL"]
  V --> F["PHANTOM plan validation"]
  F --> DB[("Source DB: constrained read-only account")]
  DB --> O["PHANTOM protected output validation"]
  O --> E["Durable EvidenceGraph release authorization event"]
  E --> Out["Protected response"]
  L -. "failure" .-> Deny["Deny; sanitized audit event"]
  A -. "failure" .-> Deny
  S -. "unsupported or unknown" .-> Deny
  P -. "stale or unverified" .-> Deny
  F -. "failure" .-> Deny
  O -. "failure" .-> Deny
  E -. "audit unavailable" .-> Deny
~~~

## APCC verification

~~~mermaid
flowchart LR
  Inputs["Policy, catalogue, SQL subset and capability versions"] --> Contract["Privacy contract"]
  Contract --> PG["PostgreSQL protected compilation"]
  Contract --> MY["MySQL protected compilation"]
  Contract --> Ref["Independent policy evaluator"]
  Data["Synthetic truth and fixed snapshots"] --> PG
  Data --> MY
  Data --> Ref
  PG --> Compare["Typed result and leakage-property comparison"]
  MY --> Compare
  Ref --> Compare
  Pandas["Independent Pandas verification"] --> Compare
  Compare --> Attest["Version-bound verification evidence"]
  Integrity["Before/after source SHA-256"] --> Attest
  Attest --> Cache["Eligible compiled contract cache"]
  Delta["Dependency change"] --> Invalidate["Invalidate affected contracts"]
  Invalidate --> Contract
~~~

## EvidenceGraph relationships

~~~mermaid
flowchart LR
  Actor["Opaque employee reference"] --> Decision["Access decision"]
  Task["Verified task and record scope"] --> Decision
  Policy["Immutable policy version"] --> Decision
  Class["Classification evidence and coverage"] --> Decision
  SQL["Literal-free SQL dependency reference"] --> Decision
  Decision --> Mask["Masking actions and contract reference"]
  Mask --> Event["Allowlisted audit event"]
  Event --> Chain["Hash-chained ordered records"]
  Chain --> Checkpoint["Ed25519-signed checkpoint"]
  Checkpoint --> Anchor["Independent external anchor"]
  Policy --> Replay["Historical decision replay"]
  Class --> Replay
  Event --> Replay
~~~

## LOCKDOWN boundaries

~~~mermaid
flowchart LR
  subgraph Users["Application zone"]
    App["Employee application"]
  end
  subgraph Trusted["Controlled gateway zone"]
    G["PROCOGNITO workload"]
    Vault["Vault: leased credentials and key references"]
    Audit["Restricted audit store"]
    Drift["Configuration and revocation checks"]
  end
  subgraph Private["Private source network"]
    DB[("PostgreSQL / MySQL")]
  end
  App -->|"Authenticated employee session and workload mTLS"| G
  G -->|"Validated TLS and restricted DB account"| DB
  Vault -->|"Short-lived credential lease"| G
  G --> Audit
  Drift -.-> G
  Drift -.-> DB
  App -. "Direct route and source credentials denied" .-> Block["Network / account boundary"]
  Admin["Separately governed privileged administration"] --> DB
~~~
