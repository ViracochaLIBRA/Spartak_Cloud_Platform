# Platform Architecture

## Purpose

Spartak Cloud separates hardware collection, durable personal storage, versioned processing and
user-facing applications. The user is the owner and control point for every future integration.

```mermaid
flowchart LR
    D["Physiological devices"] --> S["Device integrations"]
    S --> A["Capture applications"]
    A -->|"Authenticated upload"| ST["Private Cloud Storage"]
    ST -->|"Finalize event"| P["Versioned processors"]
    P --> F["Firestore metadata and results"]
    F --> W["User workspace"]
    F --> C["Consent and grants"]
    C --> API["External API - Beta"]
    API --> X["Approved external services"]
```

## Alpha components

### Device integration

`BrainLinkProSDK_Unity6` adapts the vendor Android SDK to Unity 6.3 and current Android Bluetooth
permissions. It is the first integration, not a platform-wide dependency.

### Capture application

`BrainLink_App` records locally first, creates crash-safe checkpoints, compresses completed
sessions and uploads through an idempotent offline queue.

### Cloud

`BrainLink_Cloud` stores raw samples as private objects, processes uploads in
`northamerica-northeast1`, writes versioned analysis documents and updates the cumulative Pass.

### Web workspace

`BrainLink_Web` reads only the authenticated user's Pass, sessions and analysis results through
Firestore Security Rules. Firebase Hosting serves the application at `spartak.cloud`.

## Trust boundaries

1. Device data is untrusted until validated by the capture and processing layers.
2. Raw recordings never become public objects.
3. Firebase Authentication establishes user identity.
4. Firestore and Storage Rules enforce ownership independently of client UI.
5. Cloud processors use managed service identity and write read-only analysis results.
6. Future external clients receive scoped derived data, not unrestricted account access.

## Platform direction

Future integrations may collect additional physiological signals. Every signal and algorithm must
carry a schema version, source device metadata, quality information and processing version.
