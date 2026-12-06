# Deployment requirements

Status: target requirements. Phase 01 provides only a diagnostic image/Compose service.
It is not a deployable database privacy system. No database, Vault, identity provider,
TLS configuration, audit store or production network is provisioned.

## Current local scaffold

Install the dev extra and use the README's Python commands. Uvicorn binds to 127.0.0.1
with access logs disabled in the supplied local command. Compose publishes only
127.0.0.1:8000 and uses a non-root, read-only, capability-dropped diagnostic container.
GET /healthz establishes process liveness; GET /readyz always returns 503.
.env.example contains placeholders and is not read by the current application.

Docker/Compose semantic validation and container execution require Docker; they were not
available on the local machine. YAML parsing cannot establish runtime topology or hardening.
The base image tag and dependency ranges are development choices, not a reproducible
production deployment. Pin reviewed image digests and a portable dependency lock before
shared deployment, and verify the package/image supply chain.

## Phase 02 prerequisites

- Select supported PostgreSQL/MySQL versions and document capability/semantic matrices.
- Build an isolated synthetic integration topology with no employee routes to source ports.
- Separate fixture-provisioning administrator identities from read-only discovery/query accounts.
- Restrict schemas/tables/functions and prohibit runtime grant changes, file/network functions,
  function installation, administrator roles and stored-data modification.
- Configure verified TLS for source connections and mTLS at approved workload boundaries;
  validate expected peer identity, CA, expiry and rotation/revocation behavior.
- Retrieve isolated, short-lived service credentials through reviewed Vault policies.
  Keep tokens, unseal material, HMAC/signing keys, certificates and credentials outside Git/images.
- Define connection/row/byte/time limits, cancellation cleanup and pool/lease renewal behavior.

Vault, database and cryptographic-library versions and licences must be reviewed at adoption.
Do not assume a PostgreSQL HMAC extension or a MySQL hash function has acceptable key custody.
Unknown or unsafe required capabilities reject the corresponding contract.

## Production acceptance gates

Complete Phase 07 audit durability, integrity, replay and external checkpoint custody;
Phase 08 LOCKDOWN enforcement, drift checks and revocation; and Phase 09 integrated
adversarial/differential testing before declaring readiness. No environment toggle in this
foundation can bypass those requirements.

Use network routes/firewalls plus database grants and credential custody to enforce the
mandatory gateway. Separate controlled privileged maintenance paths with independent
authorization/audit. mTLS authenticates workloads; employee role/task authority still needs
trusted integration. Database-host and privileged administrator compromise remain residual risks.

Bind active plans to policy, catalogue, schema, capability, identity/task, compiler and
key/security-state versions. Detect relevant configuration drift and close affected
execution until verified recovery. Deny on missing identity, Vault, audit durability,
required validation or expired/stale state. Drain/revoke stale pools and test in-flight work.

## Operational preparation

Define durable sanitized audit retention, independent signing/anchor custody, immutable
policy/rule artifacts and controlled investigation access. Logs, traces, errors, metrics,
database statement logs and backups must not become uncontrolled copies of PII/literals.
Review all observability and source-side logging paths explicitly.

Runbooks must cover identity/certificate/key rotation, lease failure, pool exhaustion,
drift/incident closure, restoration, audit verification, checkpoint recovery and rollback.
Measure recovery/revocation bounds, test restore procedures and preserve incident evidence.
Readiness must depend on accepted controls, not just process or database liveness.

Public demonstrations use synthetic fixtures only and must describe implemented scope.
Publishing or changing remote/server settings requires the owner's explicit authorization.
The later dashboard must not widen source network access or expose unmasked evidence.
