# Alpha Acceptance Record

Release: `v0.1.0-alpha`

## Automated gates

- Cloud: 8 tests passed on 2026-07-16.
- Cloud: Ruff static checks passed on 2026-07-16.
- Web: TypeScript and Vite production build passed on 2026-07-16.
- Web: desktop and mobile layouts checked without horizontal overflow.
- Web: production HTTPS entry point loaded without browser console errors.

## Physical-device acceptance

Test hardware:

- Google Pixel 10
- BrainLink Pro
- Unity `6000.3.9f1`

The user completed the App Alpha flow on 2026-07-16:

- Account sign-in and persistent connection indicators.
- BrainLink scan, BLE connection and live EEG values.
- Rest, work, meditation and learning session modes.
- Normal completion and interrupted-session recovery.
- Offline queue and upload after network restoration.
- Cloud processing, per-session analysis and cumulative Pass update.
- Web authentication, Pass overview, session list and analysis view.

## Security acceptance

- Firestore and Storage Rules use a deny-by-default fallback.
- User session and Pass reads require matching Firebase UID.
- Analysis and aggregate writes are server-only.
- Research access contracts require explicit project membership.

## Remaining Beta tests

- Automated two-account ownership-isolation integration test.
- Account export and deletion acceptance tests.
- External API scope and grant-revocation tests.
- Broader Android device and additional sensor coverage.
