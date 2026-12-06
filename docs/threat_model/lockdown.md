# LOCKDOWN trust boundaries

Status: proposed deployment requirements. Phase 01 local scaffolding is not a mandatory production gateway and does not establish mTLS, Vault, credential revocation or drift enforcement.

## Required boundary

Employee clients reach only the privacy gateway. Database listeners remain on private networks and accept only approved gateway/service identities and restricted administrative paths. Employee workstation networks cannot reach database ports. An API deployment without these restrictions does not satisfy mandatory gateway enforcement.

Separate discovery and protected-query service privileges where practical. Accounts must be read-only for business records, cannot create functions/extensions, access server files, change grants or assume administrator roles. Database owners are not runtime accounts. SQL-level privilege limits complement AST restrictions; neither replaces the other.

## Identity and secrets

Use short-lived database credentials from an approved Vault policy, scoped to service, environment and role. Runtime configuration contains secret references rather than committed credentials. Credentials are never sent to clients or logged. Pools must stop using revoked/expired credentials and reconnect under renewed leases; renewal failure denies new protected work.

mTLS verifies peer identities, certificate validity, approved issuers and expected service names. Rotation and revocation behavior must be demonstrated, including failure of stale pooled sessions. Private keys, generated certificates, Vault tokens and unseal material remain outside Git. Local self-signed test material, if generated later, is explicitly disposable and ignored.

## Drift and response

The approved baseline covers listeners, routes/firewalls, database privileges, TLS settings, service identity, credential TTL, key access, source capabilities and audit sink/anchor configuration. Periodic rechecks and change events compare actual state with that baseline. Relevant drift invalidates contracts and blocks protected execution until revalidation succeeds.

On compromise or drift: deny new sessions, cancel affected requests where safe, revoke credentials and sessions, drain/invalidate pools, retain sanitized incident evidence, restore the approved baseline, reissue identities and revalidate capabilities/contracts. Recovery is not complete because a health endpoint returns 200.

## Acceptance tests

Attempt direct database connection from an unauthorized client network and identity; assert rejection. Attempt using revoked and expired credentials and certificates, including established sessions. Change grants, TLS settings and capability configuration; assert detection, fail-closed behavior, audit events and verified recovery. Network routing, TLS and ACL tests require a real isolated deployment; a Compose network declaration alone is insufficient evidence.
