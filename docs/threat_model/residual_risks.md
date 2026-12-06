# Residual security risks

Status: acknowledged design limits; no claim of complete leakage prevention or production certification.

- A privileged database administrator or database-host attacker can read or change source data outside the gateway. Host, hypervisor and control-plane compromise can defeat network and credential controls.
- A compromised gateway process can observe transient discovery samples and any raw values explicitly processed there. Avoiding persistence reduces exposure; it does not provide a hard memory-erasure guarantee in Python.
- Format and checksum rules cannot identify every kind of personal or financial information. Rare, encrypted, malformed, embedded or context-dependent data may be missed. Sampling has selection bias; unresolved fields stay protected.
- Repeated allowed requests, timing, row existence, NULLness, resource use, external knowledge and colluding employees can reveal information. Initial SQL restrictions reduce some channels without proving universal noninterference.
- Partial masking retains information. HMAC retains equality within an authorized domain and is vulnerable to guessing after key compromise. Neither transformation automatically makes data anonymous.
- Incorrect identity/task assignments or policy definitions can authorize excessive disclosure. Verification can find implementation mismatches, but cannot infer the organization's correct business purpose.
- Finite PostgreSQL/MySQL fixtures do not prove equivalence across every configuration, driver, collation, upgrade or query. Fingerprint and invalidation coverage can itself be incomplete.
- Hash chains and signatures detect certain changes relative to trusted anchors. They cannot establish truthful event generation after endpoint compromise or prevent deletion of all anchors by a sufficiently privileged attacker.
- A committed output event does not prove client receipt; a network failure can create an uncertain delivery state. Recovery records uncertainty.
- Dependencies, certificates, Vault configuration and operator actions remain part of the trusted computing base. Availability can be reduced intentionally by fail-closed operation.

Each later phase must identify which risks it reduces, test its assumptions and retain unresolved risks in release documentation. Do not replace these statements with claims that PHANTOM, APCC or LOCKDOWN prevents every possible attack.
