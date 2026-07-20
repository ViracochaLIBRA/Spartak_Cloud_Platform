# Compatibility Matrix

Evidence updated for `ASN-0010` on 2026-07-19. `PASS` means the named consumer executed locally. `PACKAGE` means the central validator checked the canonical fixture and its semantics. `NOT_RUN` is not a pass.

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
| M-011 deterministic NEUROMIRROR | PASS | PASS | PASS | NOT_RUN |
| M-012 NEUROMETER Timeline point | PASS | PASS | PASS | NOT_APPLICABLE |
| M-013 NEUROMIRROR Pattern Set | PASS | PASS | PASS | NOT_APPLICABLE |
| M-014 NEUROMIRROR Profile | PASS | PASS | PASS | NOT_APPLICABLE |
| M-015 Controlled AI Explanation | PASS | PASS | PASS | NOT_APPLICABLE |

## Executed Checks

- Package: the standard-library validator applies ten declared JSON Schemas through 26 fixture/schema checks, then checks twelve deterministic scenarios, semantic rules and the complete SHA-256 inventory.
- Cloud: the full pytest suite passed with 62 tests, including exact Timeline point generation, rejection of incomplete evidence, deterministic NEUROMIRROR boundaries, the real processor and idempotency guards; Ruff passed.
- Package 1.3.0 keeps existing fields unchanged and adds `analysis.finalResult`; older App/Web consumers may ignore it.
- Package 1.4.0 adds owner-scoped session-pair results and optional `analysis.pairResult`; existing single-session consumers remain compatible.
- Package 1.5.0 adds owner-scoped rolling Personal Baseline documents and optional `analysis.personalBaseline`; existing session and pair consumers remain compatible.
- Package 1.6.0 adds deterministic NEUROMIRROR evidence and recommendation codes; no AI, forecast or command behavior is included.
- Package 1.6.1 marks the same calculations as `deterministic_facts / session_observation`; formulas and recommendation codes are unchanged.
- Package 1.7.0 adds an idempotent session-level NEUROMETER timeline point with explicit source, context, quality and version evidence.
- Package 1.8.0 adds bounded evidence-linked NEUROMIRROR pattern classification for exact comparable contexts; it does not add a profile, forecast or AI text.
- Package 1.9.0 adds a structured cross-context NEUROMIRROR profile that remains building until evidence minimums are met and contains no AI narrative.
- Package 2.0.0 adds a provider-bounded AI explanation envelope with evidence citations and a hard Profile maturity gate.
- Web: eleven tests passed against the same pure production mappers and timeline summary used by the Firebase adapter; production and fixture builds passed. Desktop and 390-pixel mobile visual checks passed with no page overflow or browser errors.
- App: the additive Unity Editor validator and complete package pin were updated, but execution remains `NOT_RUN`. The isolated Unity 6000.3.9f1 offline compile could not resolve the project's existing Firebase and UGUI package assemblies, and the main project was already open in another Unity process. No production assembly or package configuration was changed to bypass this limitation.

## Review Requirement

Run `BrainLink/Validate Canonical Contract Fixtures` in a normally configured Unity Editor before accepting the App row. Independent AI Architect review is required before merge or handoff acceptance.
