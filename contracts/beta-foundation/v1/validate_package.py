from __future__ import annotations

from datetime import datetime
import hashlib
import json
from pathlib import Path
import re
from typing import Any


ROOT = Path(__file__).resolve().parent
OUTCOMES = {"accept", "schema_reject", "semantic_reject", "unsupported_version"}


def load_json(relative_path: str) -> dict[str, Any]:
    with (ROOT / relative_path).open(encoding="utf-8") as source:
        return json.load(source)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def _type_matches(instance: Any, expected: str) -> bool:
    if expected == "object":
        return isinstance(instance, dict)
    if expected == "array":
        return isinstance(instance, list)
    if expected == "string":
        return isinstance(instance, str)
    if expected == "boolean":
        return isinstance(instance, bool)
    if expected == "integer":
        return isinstance(instance, int) and not isinstance(instance, bool)
    if expected == "number":
        return isinstance(instance, (int, float)) and not isinstance(instance, bool)
    if expected == "null":
        return instance is None
    return False


def _resolve_ref(root_schema: dict[str, Any], reference: str) -> dict[str, Any]:
    require(reference.startswith("#/"), f"Only local schema references are supported: {reference}")
    value: Any = root_schema
    for token in reference[2:].split("/"):
        value = value[token.replace("~1", "/").replace("~0", "~")]
    require(isinstance(value, dict), f"Schema reference is not an object: {reference}")
    return value


def schema_errors(
    instance: Any,
    schema: dict[str, Any],
    root_schema: dict[str, Any] | None = None,
    path: str = "$",
) -> list[str]:
    root_schema = root_schema or schema
    if "$ref" in schema:
        return schema_errors(instance, _resolve_ref(root_schema, schema["$ref"]), root_schema, path)

    errors: list[str] = []
    if "const" in schema and instance != schema["const"]:
        errors.append(f"{path}: expected constant {schema['const']!r}")
    if "enum" in schema and instance not in schema["enum"]:
        errors.append(f"{path}: value is outside enum")

    expected_type = schema.get("type")
    if expected_type and not _type_matches(instance, expected_type):
        errors.append(f"{path}: expected {expected_type}")
        return errors

    if "anyOf" in schema and not any(not schema_errors(instance, candidate, root_schema, path) for candidate in schema["anyOf"]):
        errors.append(f"{path}: does not match any allowed schema")
        return errors
    if "not" in schema and not schema_errors(instance, schema["not"], root_schema, path):
        errors.append(f"{path}: matches prohibited schema")
        return errors

    if isinstance(instance, str):
        if len(instance) < schema.get("minLength", 0):
            errors.append(f"{path}: shorter than minLength")
        if "maxLength" in schema and len(instance) > schema["maxLength"]:
            errors.append(f"{path}: longer than maxLength")
        if "pattern" in schema and re.search(schema["pattern"], instance) is None:
            errors.append(f"{path}: pattern mismatch")
        if schema.get("format") == "date-time":
            try:
                parsed = datetime.fromisoformat(instance.replace("Z", "+00:00"))
                if parsed.tzinfo is None:
                    raise ValueError("timezone required")
            except ValueError:
                errors.append(f"{path}: invalid date-time")

    if isinstance(instance, (int, float)) and not isinstance(instance, bool):
        if "minimum" in schema and instance < schema["minimum"]:
            errors.append(f"{path}: below minimum")
        if "maximum" in schema and instance > schema["maximum"]:
            errors.append(f"{path}: above maximum")

    if isinstance(instance, list) and "items" in schema:
        for index, item in enumerate(instance):
            errors.extend(schema_errors(item, schema["items"], root_schema, f"{path}[{index}]"))

    if isinstance(instance, dict):
        for name in schema.get("required", []):
            if name not in instance:
                errors.append(f"{path}: missing required property {name}")
        properties = schema.get("properties", {})
        for name, property_schema in properties.items():
            if name in instance:
                errors.extend(
                    schema_errors(instance[name], property_schema, root_schema, f"{path}.{name}")
                )
        additional = schema.get("additionalProperties", True)
        unknown = set(instance) - set(properties)
        if additional is False:
            errors.extend(f"{path}: unexpected property {name}" for name in sorted(unknown))
        elif isinstance(additional, dict):
            for name in sorted(unknown):
                errors.extend(
                    schema_errors(instance[name], additional, root_schema, f"{path}.{name}")
                )

    for item in schema.get("allOf", []):
        errors.extend(schema_errors(instance, item, root_schema, path))
    if "if" in schema and not schema_errors(instance, schema["if"], root_schema, path):
        errors.extend(schema_errors(instance, schema.get("then", {}), root_schema, path))

    return errors


def resolve_instance(document: dict[str, Any], pointer: str) -> Any:
    require(pointer.startswith("/"), f"Instance path must be a JSON pointer: {pointer}")
    value: Any = document
    for token in pointer[1:].split("/"):
        key = token.replace("~1", "/").replace("~0", "~")
        value = value[int(key)] if isinstance(value, list) else value[key]
    return value


def validate_session(session: dict[str, Any]) -> bool:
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


def validate_scenario(fixture: dict[str, Any]) -> None:
    scenario = fixture["scenario"]
    payload = fixture["payload"]
    require(fixture["synthetic"] is True, f"{scenario}: fixtures must be synthetic")
    require(fixture["expectedOutcome"] in OUTCOMES, f"{scenario}: unknown outcome")
    if scenario == "M-001":
        require(validate_session(payload["session"]), "M-001: invalid session")
        require(payload["analysis"]["status"] == "ready", "M-001: analysis not ready")
        neurodata = payload["analysis"]["neurodata"]
        matrix = neurodata["matrix"]
        require(matrix["origin"] == "bottom-left", "M-001: matrix origin drift")
        require(matrix["traversal"] == "left-to-right-bottom-to-top", "M-001: matrix traversal drift")
        require(len(neurodata["frequencyAnchorsHz"]) == 9, "M-001: frequency anchor count drift")
        require(len(matrix["rawCells"]) == 9 and len(matrix["normalizedCells"]) == 9, "M-001: matrix size drift")
        require(len(matrix["rows"]) == 3 and len(matrix["columns"]) == 3 and len(matrix["diagonals"]) == 2, "M-001: derivative size drift")
        require(abs(sum(matrix["rawCells"]) - matrix["total"]) < 1e-6, "M-001: raw matrix total drift")
        require(abs(sum(matrix["normalizedCells"]) - 1.0) < 1e-5, "M-001: normalized matrix total drift")
        libra_x = payload["analysis"]["libraXCandidate"]
        require(libra_x["profileId"] == "spiral-rows-70-20-10", "M-001: LIBRA-X profile drift")
        require(libra_x["referenceRows"] == [0.7, 0.2, 0.1], "M-001: LIBRA-X reference drift")
        require(len(libra_x["observedRows"]) == 3 and len(libra_x["signedDeviationPp"]) == 3, "M-001: LIBRA-X vector size drift")
        require(abs(libra_x["euclideanDistance"] - 0.006083) < 1e-9, "M-001: LIBRA-X distance drift")
        require(abs(libra_x["candidateConformityPct"] - 99.3917) < 1e-9, "M-001: LIBRA-X conformity drift")
        require(libra_x["experimental"] is True, "M-001: LIBRA-X boundary drift")
        final_result = payload["analysis"]["finalResult"]
        state = final_result["neurometer"]["stateIndicators"]
        matrix_indicators = final_result["neurometer"]["matrixIndicators"]
        require(final_result["quality"]["gate"] == "usable", "M-001: quality gate drift")
        require(abs(state["recovery"]["value"] - 83.101) < 1e-9, "M-001: Recovery drift")
        require(abs(state["readiness"]["value"] - 71.8972) < 1e-9, "M-001: Readiness drift")
        require(state["readiness"]["value"] == state["neuroScore"]["value"], "M-001: NeuroScore drift")
        require(matrix_indicators["dominantCell"]["value"] == "C1", "M-001: dominant cell drift")
        require(final_result["osi"]["baselineStatus"] == "unavailable", "M-001: baseline invented")
        require(final_result["osi"]["baselineDelta"] is None, "M-001: baseline delta invented")
        require(payload["passAggregate"]["sessionCount"] == 1, "M-001: aggregate mismatch")
        require((ROOT / payload["sampleFile"]).is_file(), "M-001: sample file missing")
    elif scenario == "M-002":
        require(payload["attempts"] > payload["expectedContributionCount"], "M-002: retry not represented")
        pair_result = payload["pairResult"]
        require(pair_result["status"] == "ready", "M-002: pair result must be ready")
        require(len(pair_result["matrixCellDeltasPp"]) == 9, "M-002: pair matrix must contain 9 cells")
        require(pair_result["metricDeltas"]["focus"] == 4.5, "M-002: focus delta changed")
        baseline = payload["personalBaseline"]
        require(baseline["status"] == "provisional", "M-002: baseline status changed")
        require(baseline["comparableSessionCount"] == 3, "M-002: baseline cohort changed")
        require(baseline["metricDeltas"]["focus"] == 8, "M-002: baseline focus delta changed")
    elif scenario == "M-003":
        require(not validate_session(payload["session"]), "M-003: invalid session was accepted")
    elif scenario == "M-004":
        frames = payload["frames"]
        require([item["sequence"] for item in frames] == list(range(len(frames))), "M-004: sequence drift")
        require([item["monotonicTime"] for item in frames] == [0, 1000], "M-004: time drift")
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
    elif scenario == "M-012":
        point = payload["timelinePoint"]
        require(point["sessionId"] == "synthetic-session-001", "M-012: source session drift")
        require(point["quality"]["gate"] == "usable", "M-012: quality gate drift")
        require(len(point["indicators"]) == 9, "M-012: indicator coverage drift")
        require(point["indicators"]["readiness"] == point["indicators"]["neuroScore"], "M-012: readiness drift")
        require(point["versions"]["timeline"] == point["algorithmVersion"], "M-012: version drift")
    elif scenario == "M-013":
        pattern_set = payload["patternSet"]
        require(pattern_set["observedPointCount"] >= 5, "M-013: evidence count drift")
        require(len(pattern_set["patterns"]) == 9, "M-013: indicator coverage drift")
        require(len(pattern_set["sourceSessionIds"]) == 5, "M-013: source evidence drift")
    elif scenario == "M-014":
        profile = payload["profile"]
        require(profile["status"] == "building", "M-014: maturity drift")
        require(len(profile["indicatorPortrait"]) == 9, "M-014: indicator coverage drift")
        require(profile["evidence"]["readyContextCount"] == 1, "M-014: context evidence drift")
    elif scenario == "M-015":
        explanation = payload["explanation"]
        require(explanation["status"] == "blocked_by_evidence", "M-015: evidence gate drift")
        require(explanation["modelPolicy"]["liveCallPerformed"] is False, "M-015: unexpected AI call")
        require(explanation["content"]["observations"] == [], "M-015: blocked explanation invented content")
    elif scenario == "M-016":
        package = payload["connectorPackage"]
        require(package["packageType"] == "CONNECTOR_PACKAGE", "M-016: package type drift")
        excluded = set(package["classification"]["excludedFieldClasses"])
        require({"raw_eeg", "credentials", "identity"} <= excluded, "M-016: prohibited classes must be excluded")
        serialized = json.dumps(package, sort_keys=True).lower()
        require("storagepath" not in serialized and "token" not in serialized, "M-016: prohibited data leaked")
    elif scenario == "M-017":
        require(set(payload["rejectedFields"]) == {"rawEeg", "storagePath", "deviceId", "email", "authToken"}, "M-017: prohibited-field coverage drift")
    elif scenario == "M-018":
        require(payload["grant"]["connectorId"] == "character.psycho.os", "M-018: trusted connector drift")
        require("revokedAt" not in payload["grant"], "M-018: active grant must omit revokedAt")
    elif scenario == "M-019":
        ledger = payload["ledger"]
        require(ledger["outcome"] == "prepared_local", "M-019: local preparation drift")
        require(ledger["deliveryState"] == "local_only_no_remote_delivery", "M-019: remote delivery claim")
    elif scenario == "M-020":
        require("raw_eeg" in payload["grant"]["allowedFieldGroups"], "M-020: forbidden group coverage drift")
    elif scenario == "M-021":
        require("payload" in payload["ledger"], "M-021: ledger leak coverage drift")


def validate_schema_checks(
    fixture: dict[str, Any],
    entry: dict[str, Any],
    schemas: dict[str, dict[str, Any]],
) -> int:
    envelope_errors = schema_errors(fixture, schemas["SC-MOCK-FIXTURE"])
    require(not envelope_errors, f"{entry['id']}: fixture envelope rejected: {envelope_errors}")
    rejected = 0
    for check in entry.get("schemaChecks", []):
        instance = resolve_instance(fixture, check["instancePath"])
        errors = schema_errors(instance, schemas[check["contract"]])
        if check["expected"] == "accept":
            require(not errors, f"{entry['id']}: {check['contract']} rejected: {errors}")
        else:
            require(bool(errors), f"{entry['id']}: {check['contract']} unexpectedly accepted")
            rejected += 1
            require(
                check.get("reasonCategory") == fixture["payload"].get("reasonCategory"),
                f"{entry['id']}: rejection reason category mismatch",
            )
    if entry["expectedOutcome"] == "schema_reject":
        require(rejected > 0, f"{entry['id']}: schema_reject lacks a rejected schema check")
    return 1 + len(entry.get("schemaChecks", []))


def verify_checksums() -> None:
    expected: dict[str, str] = {}
    for line in (ROOT / "checksums.sha256").read_text(encoding="ascii").splitlines():
        digest, relative_path = line.split("  ", 1)
        expected[relative_path] = digest
    actual_files = {
        path.relative_to(ROOT).as_posix()
        for path in ROOT.rglob("*")
        if path.is_file() and path.name != "checksums.sha256"
    }
    require(set(expected) == actual_files, "Checksum inventory does not match package files")
    for relative_path, digest in expected.items():
        actual = hashlib.sha256((ROOT / relative_path).read_bytes()).hexdigest()
        require(actual == digest, f"Checksum mismatch: {relative_path}")


def main() -> None:
    manifest = load_json("manifest.json")
    require(manifest["packageVersion"] == "2.2.0", "Unsupported package version")
    schemas: dict[str, dict[str, Any]] = {}
    for contract in manifest["contracts"]:
        schema = load_json(contract["schema"])
        require(schema["$schema"].endswith("2020-12/schema"), f"{contract['id']}: schema draft mismatch")
        require(schema["type"] == "object", f"{contract['id']}: root must be object")
        schemas[contract["id"]] = schema

    ids: set[str] = set()
    scenarios: set[str] = set()
    schema_check_count = 0
    for entry in manifest["fixtures"]:
        fixture = load_json(entry["path"])
        require(entry["id"] == fixture["fixtureId"], f"{entry['id']}: id mismatch")
        require(entry["scenario"] == fixture["scenario"], f"{entry['id']}: scenario mismatch")
        require(entry["expectedOutcome"] == fixture["expectedOutcome"], f"{entry['id']}: outcome mismatch")
        require(entry["id"] not in ids, f"Duplicate fixture id: {entry['id']}")
        ids.add(entry["id"])
        scenarios.add(entry["scenario"])
        schema_check_count += validate_schema_checks(fixture, entry, schemas)
        validate_scenario(fixture)

    require(scenarios == {f"M-{index:03d}" for index in range(1, 22)}, "Scenario coverage must be M-001..M-021")
    verify_checksums()
    print(
        f"Validated {len(schemas)} contracts, {len(ids)} synthetic fixtures "
        f"and {schema_check_count} schema checks."
    )


if __name__ == "__main__":
    main()
