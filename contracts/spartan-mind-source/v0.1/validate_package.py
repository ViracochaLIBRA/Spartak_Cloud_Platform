from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent
REQUIRED_BANDS = {"delta", "theta", "lowAlpha", "highAlpha", "lowBeta", "highBeta", "lowGamma", "highGamma"}
FORBIDDEN_FIELDS = {"rawEeg", "sourcePath", "sourceBucket", "deviceId", "email", "authToken"}


def load(relative_path: str) -> dict[str, Any]:
    return json.loads((ROOT / relative_path).read_text(encoding="utf-8"))


def is_valid(payload: dict[str, Any]) -> bool:
    required = {"shadowSourceId", "idempotencyKey", "ownerId", "sessionId", "sourceGeneration", "sourceArchiveRef", "sessionRecordedAt", "targetCompleted", "mode", "activity", "phase", "bands", "quality", "sourceAlgorithmVersion", "sourceContractVersion"}
    if not required <= payload.keys() or FORBIDDEN_FIELDS & payload.keys() or payload["sourceContractVersion"] != "spartan-mind-source-v0.1":
        return False
    try:
        datetime.fromisoformat(payload["sessionRecordedAt"].replace("Z", "+00:00"))
    except ValueError:
        return False
    bands, quality = payload["bands"], payload["quality"]
    return set(bands) == REQUIRED_BANDS and all(isinstance(value, (int, float)) and value >= 0 for value in bands.values()) and 0 <= quality["signalQuality"] <= 1 and quality["sourceIntegrity"] in {"COMPLETE", "INCOMPLETE"}


def main() -> None:
    manifest = load("manifest.json")
    for entry in manifest["fixtures"]:
        fixture = load(entry["path"])
        valid = is_valid(fixture["payload"])
        if fixture["synthetic"] is not True or valid != (entry["expectedOutcome"] == "VALID"):
            raise ValueError(f"Unexpected outcome: {entry['id']}")
    print(f"Validated 1 contract and {len(manifest['fixtures'])} synthetic fixtures.")


if __name__ == "__main__":
    main()
