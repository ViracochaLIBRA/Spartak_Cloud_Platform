# Trusted Connector Grant and Delivery Ledger 0.1

`Character.Psycho.OS` is a trusted connector identifier, not a connection.  This contract governs local preparation only: no network request, credential, queue, retry or remote receipt exists.

An owner creates a grant for a non-empty exact subset of the six declared `CONNECTOR_PACKAGE 0.1` field groups. RAW EEG and samples, storage paths, device identifiers, identity/email, credentials, unrestricted history and internal notes are never grantable.

The trusted server evaluates `expiresAt`. An active grant becomes effectively expired at or after that instant; owner revocation is irreversible. A ledger entry contains only grant/result/version references, an opaque SHA-256 idempotency key, one local outcome and a reason. It never contains a package or claims remote delivery.

Preparation key: `sha256(grantId + ':' + sourceResultId + ':' + packageVersion)`. Repeating the same key yields `duplicate_suppressed` and does not create a second preparation record.
