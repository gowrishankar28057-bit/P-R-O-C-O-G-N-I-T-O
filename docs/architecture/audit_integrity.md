# Audit integrity and checkpoints

Status: proposed cryptographic design. Hash chaining and Ed25519 signing are not implemented or validated in Phase 01.

## Canonical hash chain

Define a versioned canonical serialization with deterministic key order, UTF-8 encoding, explicit scalar types and prohibited nonfinite numbers. Compute each event hash as SHA-256 of a domain separator, stream ID, sequence number, previous hash and canonical allowlisted event bytes, using unambiguous length delimiters. The genesis record identifies the stream and serialization version. Timestamp order does not replace a sequence number.

An append authority serializes sequence allocation or uses a transactionally enforced compare-and-append operation. Concurrent writers cannot independently choose the same next sequence. Partitioned streams must have explicit identities and independent checkpoints; silently merging partial chains is prohibited.

## Ed25519 checkpoints

A checkpoint signs a domain-separated canonical structure containing stream ID, covered sequence interval, chain head, previous checkpoint reference, schema version, signing key ID and issuance time. Keep signing keys outside the event store, preferably in an approved key service with restricted signing use. Publish or retain signed checkpoints in a separate trust domain so an attacker who rewrites the event store cannot simply replace the anchor.

Verification checks serialization, every sequence/link, event hash, checkpoint signature, key validity, checkpoint continuity and the externally expected latest anchor. Key rotation retains public verification keys and a signed transition. Revocation policy must distinguish signatures made before compromise from signatures whose trust can no longer be established.

## Detection claims and limits

Test event modification, deletion, insertion, reordering, duplication, forked heads, invalid signatures and key substitution. Interior changes break subsequent links. Tail truncation is detectable only relative to a trusted checkpoint or an externally known sequence expectation. An attacker controlling both event storage and all signing/anchoring infrastructure can forge a coherent history. A correct chain does not establish that the original event description was truthful or complete.

Audit completeness therefore also requires lifecycle reconciliation: each dispatched request has a prior intent and a terminal or explicitly unknown outcome; each output release has a durable decision and masking outcome. Durable storage failures block protected output. Cryptographic tests and failure-injection tests are separate acceptance requirements.
