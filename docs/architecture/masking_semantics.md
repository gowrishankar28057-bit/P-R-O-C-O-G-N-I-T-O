# Masking semantics

Status: proposed contract. No masking function or query rewrite is implemented in Phase 01.

VEIL transforms query results without updating stored source records. Every field has an explicit output schema and mask specification. SQL NULL is preserved as NULL unless a reviewed policy deliberately conceals nullness; this choice itself can disclose information and is part of the privacy contract. Empty string, whitespace, numeric zero and NULL are not interchangeable.

| Mode | Proposed semantics | Required evidence |
|---|---|---|
| `REDACT` | Return a contract-defined nullable output or constant token, independent of original length; specify the output type | NULL and all source types follow the agreed output schema |
| `PARTIAL` | Expose only an explicit prefix/suffix and replace the rest; short values cannot reveal more characters than the policy permits | Boundary lengths, Unicode, empty strings, NULLs and malformed inputs |
| `HMAC_SHA256` | HMAC-SHA256 over a domain-separated, canonical typed value using a protected secret; output fixed hex or bytes as specified | Published HMAC vectors, encoding parity, key versions, domains and rotation |

Partial masking counts Unicode code points only if both databases provide the same validated semantics. Grapheme-cluster behavior, byte encodings and collation differences must not be assumed equal. For an account suffix policy, a value shorter than the permitted suffix is fully redacted unless a reviewed policy says otherwise.

## HMAC contract

The domain includes a format version, tenant, authorized purpose/linkage domain, semantic field family and key version, each length-delimited. Input serialization distinguishes types, NULL, empty text, decimal scales where relevant, Unicode normalization and timestamp timezones. No lossy float conversion is allowed for monetary fields. Shared domains enable linkage and therefore require explicit authorization; different domains must resist accidental linkage. HMAC is pseudonymization, not anonymization or encryption.

The secret belongs in Vault or an equivalent approved runtime secret provider, never a policy file, source repository, SQL literal, audit event or application log. Key handles and versions can be recorded. Rotation changes outputs; policies and contracts pin the version. A compromised key combined with low-entropy source values permits guessing attacks and requires revocation and revalidation.

## Database execution policy

Database-side redaction or partial masking is preferred where semantics and driver behavior are validated. PostgreSQL extensions or MySQL-specific functions are capabilities, not assumed portable features. Unkeyed `SHA2` is not an HMAC implementation. Unsupported keyed-hash capability causes the relevant contract to be rejected unless a separately reviewed bounded gateway-side execution mode is explicitly enabled in a later phase. That mode would expand the raw-data trust boundary and needs separate audit, memory and operational controls.

PHANTOM checks the protected output schema and canaries on synthetic fixtures. These checks complement compiler verification; they do not reliably detect every possible raw-value leak by inspecting arbitrary production output.
