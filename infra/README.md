# Infrastructure scope

Only a diagnostic Dockerfile and Compose service exist. They provide no real database
isolation, Vault integration, TLS, employee identity or audit storage. Their configuration
is an example for local scaffold inspection, not a deployable privacy enforcement system.

Phase 02 establishes private read-only source connectivity and credential prerequisites.
Phase 08 completes LOCKDOWN drift/revocation/bypass enforcement. See
[deployment requirements](../docs/deployment/requirements.md).
