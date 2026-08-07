# Spartak.Cloud Beta Foundation Contract Fixtures v1

This package is the language-neutral fixture source approved by `DEC-0004` and scoped by `ASN-0005`.

## Rules

- Every fixture is synthetic and deterministic.
- Package `1.3.0` adds an optional versioned `FINAL_RESULT 0.1` with deterministic NEUROMETER indicators, Recovery, Readiness/NeuroScore and session OSI.
- Package `1.4.0` adds `SC-SESSION-PAIR-RESULT 0.1` for signed Programming After-minus-Before comparisons.
- Package `1.5.0` adds `SC-PERSONAL-BASELINE-COMPARISON 0.1` for same-user, same-Activity and same-Phase rolling comparisons.
- Package `1.6.0` adds deterministic `SC-NEUROMIRROR-RESULT 0.1` with evidence-backed observation and one bounded next action.
- Package `1.6.1` adds optional semantic markers that identify this result as deterministic session facts, not a complete NEUROMIRROR profile.
- Package `1.7.0` adds one versioned `NEUROMETER Timeline Point 0.1` per completed session; it contains observed values only and does not interpolate, forecast or interpret a personal pattern.
- Package `1.8.0` adds deterministic `NEUROMIRROR Pattern Set 0.1` evidence for one exact Activity, Phase and indicator; it does not create a profile, forecast, causal claim or AI text.
- Package `1.9.0` adds structured `NEUROMIRROR Profile 0.1` evidence across ready contexts; it contains deterministic classifications only and no generated personality narrative.
- Package `2.0.0` adds `Controlled AI Explanation 0.1`: evidence gating, bounded model policy and verifiable citations; it performs no provider call while Profile evidence is building.
- Package `2.1.0` adds `CONNECTOR_PACKAGE 0.1`: a local-only envelope for permitted processed fields and a catalog vocabulary for system, trusted and public connectors. It creates no grant, delivery, transport or external connection.
- Package `2.1.1` security-corrects `CONNECTOR_PACKAGE 0.1`: every payload block is structurally allowlisted, and synthetic negative coverage proves that prohibited nested fields are schema-rejected.
- Package `1.2.0` added the optional experimental `LIBRA-X Candidate 0.1` interpretation alongside the existing `NEURODATA 0.1` observation.
- LIBRA-X Candidate `0.1` compares bottom/middle/top row weights with the provisional `70/20/10` profile; it is not a validated norm.
- Fibonacci values are frequency anchors, not a medical norm or an ideal EEG power distribution.
- Matrix coordinates start at the bottom-left: C1-C3 are the bottom row, C4-C6 the middle row and C7-C9 the top row. Each row runs left to right.
- `SC-SESSION-METADATA`, `SC-ANALYSIS-RESULT`, `SC-PROCESSING-STATE` and `SC-PASS-AGGREGATE` preserve Alpha field names and meaning.
- `SC-SENSOR-FRAME` and `SC-MOCK-FIXTURE` are test-only proposed contracts at version `0.1`.
- Invalid fixtures declare an expected reason category; language-specific error text is not canonical.
- Consumer pins include the SHA-256 of both the manifest and the complete checksum inventory.
- This package does not authorize runtime migration, deployment or production data access.

## Validate

```text
python contracts/beta-foundation/v1/validate_package.py
```

The validator uses only the Python standard library. It applies the package's supported JSON Schema 2020-12 keywords to fixture envelopes and declared payload instances, then verifies scenario semantics, synthetic-data markers and the complete SHA-256 inventory.

Execution evidence and per-language coverage are recorded in [`COMPATIBILITY_MATRIX.md`](COMPATIBILITY_MATRIX.md).
