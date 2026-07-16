# Security Baseline

Physiological recordings and derived profiles are sensitive personal data.

## Alpha controls

- Firebase Authentication for App and Web identity.
- Deny-by-default Firestore and Storage Rules.
- User ownership checks on profiles, sessions, analysis and Pass documents.
- Raw recordings stored as private Cloud Storage objects.
- Server-only writes for analysis, Pass aggregates, audit logs and research exports.
- Role contracts for `user`, `researcher` and `admin`.
- Research access requires both role and project membership.
- No service-account keys or production secrets committed to repositories.
- HTTPS on `spartak.cloud` and `www.spartak.cloud`.

## Release requirements

- Validate Firestore and Storage Rules in emulators before deployment.
- Run Cloud unit and contract tests.
- Record exact component commits in the release manifest.
- Monitor Cloud Functions failures and Firebase billing alerts.
- Never expose raw EEG through public download URLs.

## Beta requirements

- OAuth 2.1 Authorization Code with PKCE for external applications.
- Explicit scopes, grant expiry, revocation and purpose limitation.
- App registration, secret rotation, rate limits and abuse controls.
- Immutable authorization and data-access audit events.
- Account export, deletion and retention workflows.
- App Check and stronger operational alerting before a public Beta.

Security controls must be reviewed whenever a new device, data class, processor or external client
is introduced.
