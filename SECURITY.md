# Security policy and engineering boundaries

PROCOGNITO is under development. Phase 01 is a non-enforcing scaffold, with no supported
production release and no claim of banking compliance or security certification.

## Reporting a concern

The owner has not designated a private vulnerability-reporting address or enabled a
repository security advisory channel in this local repository. A verified private channel
must be established before a public release. Until then, contact a project maintainer through
an independently verified private route. Do not post real customer data, secrets, unmasked
responses or exploit details for a live deployment in a public issue.

Reports should identify the affected version/commit, component, synthetic reproduction,
expected/observed behavior, preconditions and suggested impact. Never include source
credentials. No bounty, response deadline or support commitment is currently established.

## Required invariants

- All employee source access passes through the enforced gateway boundary.
- Identity, role and task authority are verified; record scope is mandatory.
- Unknown policy, unresolved fields, stale evidence, unsupported SQL, failed validation
  and required-audit failure must prevent disclosure.
- Source reads must not modify stored data; discovery accounts have bounded read access.
- Raw samples are transient. No raw PII, query literals, credentials or unmasked results
  may enter audit, persistent catalogue, logs, exceptions or benchmark artifacts.
- Hashing means domain-separated HMAC-SHA256 with protected keys, not bare SHA-256 of PII.
- Checkpoint signing uses Ed25519 with separate signing keys and independent external anchors.
- A network diagram, mTLS certificate or successful health check is not evidence of authorization.
- Approved plans and decisions are bound to policy, identity, schema, classification,
  capability and security-state versions; revocation and drift invalidate dependents.

## Threat assumptions and limitations

The design targets excess employee access, malicious supported queries, stale policy,
bypass attempts within managed infrastructure and audit manipulation under documented
trust assumptions. A privileged administrator or database-host compromise can access source
data outside the gateway's control. Timing, volume, repeated-query and auxiliary-information
leakage cannot be claimed universally prevented. HMAC output is pseudonymous and can reveal
equality/frequency. See the [threat model](docs/threat_model/model.md) and
[residual risks](docs/threat_model/residual_risks.md).

## Release requirements

No production use before the ROADMAP acceptance criteria for identity, source least
privilege, private networking, mTLS, Vault leases, audit durability/checkpoints, selective
invalidation, adversarial tests and independently reproduced cross-database behavior pass.
Record evidence, limitations and unresolved findings. Never place keys, certificates,
credentials or production datasets in Git, image layers or public CI artifacts.
