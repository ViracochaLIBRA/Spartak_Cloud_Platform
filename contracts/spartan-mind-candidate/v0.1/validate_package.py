from __future__ import annotations

from datetime import datetime
import hashlib
import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent
EXPECTED = {f"F-{index:03d}" for index in range(1, 11)}


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def load(relative_path: str) -> dict[str, Any]:
    return json.loads((ROOT / relative_path).read_text(encoding="utf-8"))


def check_input(payload: dict[str, Any]) -> None:
    required = {"sessionId", "ownerId", "sessionRecordedAt", "mode", "activity", "phase", "targetCompleted", "sourceArchiveRef", "inputContractVersion", "bands", "quality"}
    require(required <= payload.keys(), "Input missing required fields")
    require(payload["inputContractVersion"] == "spartan-mind-input-v0.1", "Input version drift")
    datetime.fromisoformat(payload["sessionRecordedAt"].replace("Z", "+00:00"))
    bands = payload["bands"]
    require(set(bands) == {"delta", "theta", "lowAlpha", "highAlpha", "lowBeta", "highBeta", "lowGamma", "highGamma"}, "Band set drift")
    require(all(isinstance(value, (int, float)) and value >= 0 for value in bands.values()), "Bands must be non-negative")
    quality = payload["quality"]
    require(0 <= quality["signalQuality"] <= 1, "signalQuality range")
    require(quality["sourceIntegrity"] in {"COMPLETE", "INCOMPLETE"}, "sourceIntegrity drift")


def validate_fixture(fixture: dict[str, Any]) -> None:
    require(fixture["synthetic"] is True, "Fixture must be synthetic")
    fixture_id = fixture["fixtureId"].split("-", 2)[0] + "-" + fixture["fixtureId"].split("-", 2)[1]
    payload = fixture["payload"]
    if fixture_id in {"F-006", "F-007"}:
        for item in payload["sessions"]:
            check_input(item)
    elif fixture_id == "F-004":
        require("highGamma" not in payload["input"]["bands"], "F-004 must omit highGamma")
    else:
        check_input(payload["input"])


def verify_checksums() -> None:
    expected = {
        relative: digest
        for digest, relative in (
            line.split("  ", 1)
            for line in (ROOT / "checksums.sha256").read_text(encoding="ascii").splitlines()
        )
    }
    actual = {
        path.relative_to(ROOT).as_posix()
        for path in ROOT.rglob("*")
        if path.is_file()
        and path.name != "checksums.sha256"
        and "__pycache__" not in path.parts
    }
    require(set(expected) == actual, "Checksum inventory mismatch")
    for relative, digest in expected.items():
        require(hashlib.sha256((ROOT / relative).read_bytes()).hexdigest() == digest, f"Checksum mismatch: {relative}")


def main() -> None:
    manifest = load("manifest.json")
    require(manifest["packageVersion"] == "0.1.0", "Unsupported package version")
    fixture_ids = set()
    for entry in manifest["fixtures"]:
        fixture = load(entry["path"])
        require(entry["id"] == fixture["fixtureId"], "Fixture ID mismatch")
        require(entry["expectedOutcome"] == fixture["expectedOutcome"], "Expected outcome mismatch")
        validate_fixture(fixture)
        fixture_ids.add(entry["id"].split("-", 2)[0] + "-" + entry["id"].split("-", 2)[1])
    require(fixture_ids == EXPECTED, "F-001..F-010 coverage required")
    verify_checksums()
    print(f"Validated 2 contracts, {len(manifest['fixtures'])} synthetic fixtures and checksum inventory.")


if __name__ == "__main__":
    main()
