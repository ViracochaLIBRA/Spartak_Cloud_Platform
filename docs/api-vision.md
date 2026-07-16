# External API Vision

## Product position

Spartak Cloud is intended to become a personal physiological data platform. External services in
wellness, learning, productivity, games and research may use user-authorized processed indicators
without becoming custodians of the complete raw history.

## Proposed Beta resources

```http
GET /v1/me/profile
GET /v1/me/pass
GET /v1/me/indicators?period=30d
GET /v1/me/sessions
GET /v1/me/sessions/{sessionId}
```

## Proposed scopes

```text
profile:read
pass:read
indicators:read
sessions:summary:read
sessions:analysis:read
```

Raw data access is intentionally excluded from the default scope set.

## Response requirements

Every derived response should include:

- schema and algorithm/model version;
- generated timestamp and aggregation period;
- confidence and signal-quality information;
- source data categories;
- experimental/non-medical disclaimer where applicable.

## Authorization model

External applications use OAuth 2.1 Authorization Code with PKCE. The user sees the requesting
application, purpose, requested scopes and expiry before approval. Grants are revocable and every
access is auditable.

The first API consumer should be a controlled pilot application. A public developer platform is
not part of Alpha.
