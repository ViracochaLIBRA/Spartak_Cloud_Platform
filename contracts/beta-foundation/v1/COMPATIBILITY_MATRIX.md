# Compatibility Matrix

Evidence recorded for `ASN-0005` on 2026-07-17. `PASS` means the named consumer executed locally. `PACKAGE` means the central validator checked the canonical fixture and its semantics. `NOT_RUN` is not a pass.

| Scenario | Package | Python / Cloud | TypeScript / Web | C# / App |
|---|---|---|---|---|
| M-001 completed session | PASS | PASS | PASS | NOT_RUN |
| M-002 duplicate/retry | PASS | PASS | PACKAGE | NOT_RUN |
| M-003 invalid metadata | PASS | PACKAGE | PACKAGE | NOT_RUN |
| M-004 deterministic frames | PASS | PACKAGE | PASS | NOT_RUN |
| M-005 processing failure | PASS | PASS | PASS | NOT_RUN |
| M-006 malformed samples | PASS | PASS | PACKAGE | NOT_RUN |
| M-007 processing lifecycle | PASS | PACKAGE | PACKAGE | NOT_RUN |
| M-008 contribution identity | PASS | PASS | PACKAGE | NOT_RUN |
| M-009 pending session | PASS | PACKAGE | PASS | NOT_RUN |
| M-010 boundary values | PASS | PACKAGE | PASS | NOT_RUN |

## Executed Checks

- Package: standard-library validator checked six schemas, ten deterministic synthetic fixtures, semantic rules and SHA-256 checksums.
- Cloud: the full pytest suite passed with 13 tests, including canonical processor, aggregate, retry identity, failure and malformed-input checks; Ruff passed.
- Web: five canonical mapping tests passed; the production build passed with the unchanged baseline output of 781.27 kB JavaScript and 234.52 kB gzip.
- App: an additive Unity Editor validator and package pin were added, but execution is `NOT_RUN`. The isolated Unity 6000.3.9f1 offline compile could not resolve the project's existing Firebase and UGUI package assemblies, and the main project was already open in another Unity process. No production assembly or package configuration was changed to bypass this limitation.

## Review Requirement

Run `BrainLink/Validate Canonical Contract Fixtures` in a normally configured Unity Editor before accepting the App row. Independent AI Architect review is required before merge or handoff acceptance.
