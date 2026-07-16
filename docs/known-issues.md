# Known Issues

## Alpha limitations

### Bluetooth radio reset

The legacy BrainLink Android SDK cannot reliably reconnect in the same application process after
Bluetooth is switched off. Active recording stops safely and stale indicators are cleared, but the
user must restart BrainLink App before scanning again.

Starting the app while Bluetooth is off is supported: enable Bluetooth, then scan.

### Hardware coverage

Only BrainLink Pro on Google Pixel 10 has completed the full physical-device acceptance flow.

### Platform controls

Account deletion, bulk data deletion, user export, external application grants and consent UI are
planned for Beta.

### Indicators

Alpha scores are deterministic experimental wellness indicators. They are not validated clinical
measurements or medical diagnoses.

### Web bundle

The Alpha Web build includes Firebase in the initial JavaScript bundle and exceeds Vite's 500 KB
warning threshold. Route-level code splitting is a Beta optimization; this does not block Alpha.
