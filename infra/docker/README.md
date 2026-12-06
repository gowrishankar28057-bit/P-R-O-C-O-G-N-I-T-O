# Diagnostic image

Build with docker compose build. This container serves only liveness and unavailable
readiness; it never connects to databases. Host publication is loopback only. No
production LOCKDOWN, TLS, Vault, private source network or audit sink is configured.
Container liveness is not enforcement readiness. Pin image digests and a reviewed
dependency lock before any shared deployment. Never bake environment files into images.
