# Spartan.Mind Shadow Source Contract v0.1

This package defines the append-only, synthetic-testable source record required by Spartan.Mind Candidate.

The source record contains only processed aggregates and safe session metadata. It must never contain RAW EEG, Storage paths, buckets, device identifiers, email addresses, or authentication data. It is separate from `eeg-v1.0` results and is intended for new sessions only.

Run `python validate_package.py` from this directory to validate the synthetic fixture package.
