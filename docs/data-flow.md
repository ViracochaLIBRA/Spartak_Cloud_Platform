# Data Flow

## Session lifecycle

1. The user signs in to BrainLink App.
2. The app connects to BrainLink Pro and records a named, typed session locally.
3. Checkpoints protect the recording against interruption or application restart.
4. The completed session enters the persistent upload queue.
5. Metadata is written to `users/{uid}/sessions/{sessionId}`.
6. Samples are uploaded to `users/{uid}/sessions/{sessionId}/samples.csv.gz`.
7. A Storage finalize event invokes the versioned EEG processor.
8. The processor writes `analysis/latest` and updates `pass/current` transactionally.
9. App and Web display the same cloud results under the user's identity.

## Current Firestore paths

```text
users/{uid}
users/{uid}/sessions/{sessionId}
users/{uid}/sessions/{sessionId}/analysis/latest
users/{uid}/pass/current
users/{uid}/passContributions/{sessionId}
```

`passContributions` is server-managed and unavailable to clients. It provides idempotent aggregate
updates when a session is reprocessed.

## Processing contract

Every result includes algorithm version, confidence, signal quality, sample count and generation
metadata. Scores currently include focus, relaxation, stability, fatigue trend and stress proxy.

The Alpha algorithm is deterministic and experimental. Model-backed results must use a new
algorithm version and preserve previous result provenance.
