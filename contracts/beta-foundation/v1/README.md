# Spartak.Cloud Beta Foundation Contract Fixtures v1

This package is the language-neutral fixture source approved by `DEC-0004` and scoped by `ASN-0005`.

## Rules

- Every fixture is synthetic and deterministic.
- `SC-SESSION-METADATA`, `SC-ANALYSIS-RESULT`, `SC-PROCESSING-STATE` and `SC-PASS-AGGREGATE` preserve Alpha field names and meaning.
- `SC-SENSOR-FRAME` and `SC-MOCK-FIXTURE` are test-only proposed contracts at version `0.1`.
- Invalid fixtures declare an expected reason category; language-specific error text is not canonical.
- This package does not authorize runtime migration, deployment or production data access.

## Validate

```text
python contracts/beta-foundation/v1/validate_package.py
```

The validator uses only the Python standard library. It verifies the manifest, JSON documents, scenario semantics, synthetic-data marker and SHA-256 checksums.

Execution evidence and per-language coverage are recorded in [`COMPATIBILITY_MATRIX.md`](COMPATIBILITY_MATRIX.md).
