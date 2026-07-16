# Spartak Cloud Platform

Spartak Cloud is a user-controlled platform for collecting, storing, processing and sharing
personal physiological data. BrainLink Pro is the first hardware integration and EEG is the
first supported signal family.

Production user workspace: [https://spartak.cloud](https://spartak.cloud)

## Alpha vertical slice

```text
BrainLink Pro -> BrainLink App -> Spartak Cloud -> BrainLink Pass -> Web workspace
```

The Alpha MVP proves the full path from physical signal capture to a private, longitudinal
user profile. External API access is a Beta capability and is not exposed in Alpha.

## Component repositories

| Component | Responsibility | Repository |
| --- | --- | --- |
| BrainLink SDK | First hardware integration and Android compatibility | [BrainLinkProSDK_Unity6](https://github.com/ViracochaLIBRA/BrainLinkProSDK_Unity6) |
| BrainLink App | Android capture, local recovery and cloud upload | [BrainLink_App](https://github.com/ViracochaLIBRA/C-UnityProjects-BrainLink_App) |
| BrainLink Cloud | Private storage, processing, Pass aggregation and security rules | [BrainLink_Cloud](https://github.com/ViracochaLIBRA/BrainLink_Cloud) |
| BrainLink Web | Authenticated user workspace at spartak.cloud | [BrainLink_Web](https://github.com/ViracochaLIBRA/BrainLink_Web) |

This repository contains platform-level documentation and release manifests. It intentionally
does not copy component source code and does not use Git submodules.

## Documentation

- [Architecture](docs/architecture.md)
- [Data flow](docs/data-flow.md)
- [Security](docs/security.md)
- [Privacy and user control](docs/privacy.md)
- [Deployment](docs/deployment.md)
- [Alpha acceptance testing](docs/testing.md)
- [Known issues](docs/known-issues.md)
- [External API vision](docs/api-vision.md)
- [Alpha roadmap](roadmap/alpha.md)
- [Beta roadmap](roadmap/beta.md)

## Release

The frozen Alpha MVP is described by
[`releases/v0.1.0-alpha.yaml`](releases/v0.1.0-alpha.yaml). Component tags and full commit
identifiers are authoritative; branch heads may continue to move after the release.

## Safety statement

Current indicators are experimental wellness metrics. They are not medical diagnoses and must
not be used as the sole basis for employment, education, insurance, clinical or other high-impact
decisions.
