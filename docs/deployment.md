# Deployment Runbook

## Production identifiers

- Firebase project: `brainlink-cloud-viracocha`
- Primary domain: `https://spartak.cloud`
- Redirect domain: `https://www.spartak.cloud`
- Firebase region: `northamerica-northeast1`
- Unity editor: `6000.3.9f1`

## Cloud verification

```powershell
python -m pip install -e ".[dev]"
python -m pytest -q
python -m ruff check src tests main.py
```

Deploy only explicitly selected Firebase resources:

```powershell
firebase deploy --only functions:process_eeg_session,firestore:rules,firestore:indexes,storage
```

## Web verification

```powershell
pnpm install
pnpm run build
firebase deploy --only hosting --project brainlink-cloud-viracocha
```

Verify both `spartak.cloud` and the Firebase default Hosting URL after deployment.

## App verification

Open `BrainLink_App` in Unity 6.3 LTS, open the production scene, select Android and run the Alpha
acceptance checklist on a physical device. Archive the tested APK checksum in the release manifest.

## Rollback

- Firebase Hosting: restore a previous release from the Hosting release history.
- Cloud Functions: deploy the previous tagged commit.
- Rules: deploy rules from the previous tagged Cloud commit.
- Android: retain the previous signed APK and never replace an existing release artifact silently.
