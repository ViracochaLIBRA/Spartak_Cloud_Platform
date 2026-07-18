from __future__ import annotations

import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent
OUTCOMES = {"accept", "schema_reject", "semantic_reject", "unsupported_version"}


def load_json(relative_path: str) -> dict:
    with (ROOT / relative_path).open(encoding="utf-8") as source:
        return json.load(source)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def validate_session(session: dict) -> bool:
    required = {
        "schemaVersion", "sessionId", "title", "sessionType", "deviceName", "startedUtc",
        "status", "durationSeconds", "sampleCount", "uploadStatus",
    }
    return (
        required <= session.keys()
        and session["schemaVersion"] == "1.0"
        and bool(session["sessionId"])
        and session["sessionType"] in {"rest", "work", "meditation", "learning"}
        and session["status"] in {"recording", "completed", "interrupted"}
        and session["durationSeconds"] >= 0
        and session["sampleCount"] >= 0
        and "T" in session["startedUtc"]
    )


def validate_scenario(fixture: dict) -> None:
    scenario = fixture["scenario"]
    payload = fixture["payload"]
    require(fixture["synthetic"] is True, f"{scenario}: fixtures must be synthetic")
    require(fixture["expectedOutcome"] in OUTCOMES, f"{scenario}: unknown outcome")
    if scenario == "M-001":
        require(validate_session(payload["session"]), "M-001: invalid session")
        require(payload["analysis"]["status"] == "ready", "M-001: analysis not ready")
        require(payload["passAggregate"]["sessionCount"] == 1, "M-001: aggregate mismatch")
        require((ROOT / payload["sampleFile"]).is_file(), "M-001: sample file missing")
    elif scenario == "M-002":
        require(payload["attempts"] > payload["expectedContributionCount"], "M-002: retry not represented")
    elif scenario == "M-003":
        require(not validate_session(payload["session"]), "M-003: invalid session was accepted")
    elif scenario == "M-004":
        frames = payload["frames"]
        require([item["sequence"] for item in frames] == list(range(len(frames))), "M-004: sequence drift")
        require(all(item["contractVersion"] == "0.1" for item in frames), "M-004: version drift")
    elif scenario == "M-005":
        require(payload["processingState"]["processingStatus"] == "failed", "M-005: state mismatch")
        require(payload["analysis"]["status"] == "failed" and payload["analysis"]["errorCode"], "M-005: failure mismatch")
    elif scenario == "M-006":
        header = (ROOT / payload["sampleFile"]).read_text(encoding="utf-8").splitlines()[0]
        require("signal" not in header, "M-006: malformed sample unexpectedly valid")
    elif scenario == "M-007":
        allowed = {tuple(item) for item in payload["allowedTransitions"]}
        require(("processing", "processed") in allowed and ("processing", "failed") in allowed, "M-007: lifecycle incomplete")
    elif scenario == "M-008":
        require(payload["first"] == payload["retry"], "M-008: retry identity drift")
        require(payload["expectedContributionCount"] == 1, "M-008: duplicate contribution")
    elif scenario == "M-009":
        require(payload["session"]["processingStatus"] == "pending" and payload["analysis"] is None, "M-009: pending analysis invented")
    elif scenario == "M-010":
        require(validate_session(payload["session"]), "M-010: boundary session invalid")
        require(payload["session"]["sampleCount"] == 0, "M-010: edge value drift")


def verify_checksums() -> None:
    expected = {}
    for line in (ROOT / "checksums.sha256").read_text(encoding="utf-8").splitlines():
        digest, relative_path = line.split("  ", 1)
        expected[relative_path] = digest
    for relative_path, digest in expected.items():
        actual = hashlib.sha256((ROOT / relative_path).read_bytes()).hexdigest()
        require(actual == digest, f"Checksum mismatch: {relative_path}")


def main() -> None:
    manifest = load_json("manifest.json")
    require(manifest["packageVersion"] == "1.0.0", "Unsupported package version")
    ids = set()
    scenarios = set()
    for contract in manifest["contracts"]:
        schema = load_json(contract["schema"])
        require(schema["$schema"].endswith("2020-12/schema"), f"{contract['id']}: schema draft mismatch")
        require(schema["type"] == "object", f"{contract['id']}: root must be object")
    for entry in manifest["fixtures"]:
        fixture = load_json(entry["path"])
        require(entry["id"] == fixture["fixtureId"], f"{entry['id']}: id mismatch")
        require(entry["scenario"] == fixture["scenario"], f"{entry['id']}: scenario mismatch")
        require(entry["expectedOutcome"] == fixture["expectedOutcome"], f"{entry['id']}: outcome mismatch")
        require(entry["id"] not in ids, f"Duplicate fixture id: {entry['id']}")
        ids.add(entry["id"])
        scenarios.add(entry["scenario"])
        validate_scenario(fixture)
    require(scenarios == {f"M-{index:03d}" for index in range(1, 11)}, "Scenario coverage must be M-001..M-010")
    verify_checksums()
    print(f"Validated {len(manifest['contracts'])} contracts and {len(ids)} synthetic fixtures.")


if __name__ == "__main__":
    main()
