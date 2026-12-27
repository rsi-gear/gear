"""Execution, evidence and objective comparisons."""

from __future__ import annotations

from typing import Any


def extract_assertions(input: dict[str, Any]) -> list[dict[str, Any]]:
    values = []
    for contract in input["contracts"]:
        observation = {
            "id": contract["id"],
            "schemaDigest": contract["digest"],
            "evidenceRefs": input["evidence_refs"],
        }
        if not input["certified"]:
            values.append(
                {
                    **observation,
                    "status": "invalid",
                    "reason": "original observation is not certified",
                }
            )
            continue
        current = input["trial"]
        for part in contract["source"]["path"].split("."):
            current = current.get(part) if isinstance(current, dict) else None
        status = None
        if contract["source"]["extractor"] == "boolean-v1" and type(current) is bool:
            status = "passed" if current else "failed"
        elif contract["source"]["extractor"] == "assertion-status-v1" and current in (
            "passed",
            "failed",
            "excluded",
        ):
            status = current
        if status is None:
            values.append(
                {
                    **observation,
                    "status": "missing" if current is None else "invalid",
                    "reason": "assertion source is absent"
                    if current is None
                    else "assertion source type does not match its contract",
                }
            )
        else:
            values.append({**observation, "status": status})
    return values


def assertion_passed(rule: str, baseline: str, candidate: str) -> bool:
    if rule == "must_pass":
        return candidate == "passed"
    if rule == "no_new_violation":
        return baseline == "failed" or candidate != "failed"
    raise ValueError("unsupported assertion protection rule")


def _assertion_slots(
    evidence: list[dict[str, Any]],
) -> dict[tuple[str, str, int], list[dict[str, Any]]]:
    cells: dict[tuple[str, str, int], list[dict[str, Any]]] = {}
    for cell in evidence:
        key = cell["candidate_id"], cell["task_id"], cell["repetition"]
        cells.setdefault(key, []).append(cell)
    return cells


def project_assertions(input: dict[str, Any]) -> list[dict[str, Any]]:
    configuration = input.get("objective") or {}
    result = []
    contracts = {item["id"]: item for item in configuration.get("assertions", [])}
    cells = _assertion_slots(input["evidence"])

    def observation(
        candidate: str, task: str, repetition: int, identifier: str
    ) -> dict[str, Any] | None:
        slot = cells.get((candidate, task, repetition), [])
        for cell in slot:
            if cell["status"] not in ("valid", "task_failed"):
                continue
            values: list[dict[str, Any]] = [
                item for item in cell.get("assertions") or [] if item["id"] == identifier
            ]
            if len(values) > 1:
                raise ValueError("duplicate independent assertion identity")
            if values and values[0]["schemaDigest"] != contracts[identifier]["digest"]:
                raise ValueError("protected assertion schema mismatch")
            if len(slot) == 1 and values:
                return values[0]
        return None

    for guard in configuration.get("assertion_protection", []):
        if (
            guard["partition"] != input.get("partition", "seed")
            or guard["task_id"] not in input["task_ids"]
        ):
            continue
        contract = contracts.get(guard["assertion_id"])
        if contract is None:
            raise ValueError("protected assertion has no frozen contract")
        for repetition in range(input["repetitions"]):
            before = observation(
                input["anchor_id"], guard["task_id"], repetition, guard["assertion_id"]
            )
            after = observation(
                input["candidate_id"], guard["task_id"], repetition, guard["assertion_id"]
            )
            outcome = "unavailable"
            if (
                before
                and after
                and all(
                    item["status"] in ("passed", "failed", "excluded") for item in (before, after)
                )
            ):
                passed = assertion_passed(guard["rule"], before["status"], after["status"])
                outcome = "passed" if passed else "failed"
            result.append(
                {
                    **guard,
                    "repetition": repetition,
                    "schemaDigest": contract["digest"],
                    "status": outcome,
                    "baseline_status": before["status"] if before else None,
                    "candidate_status": after["status"] if after else None,
                }
            )
    return result


def assertion_rows(input: dict[str, Any]) -> list[dict[str, Any]]:
    """Operator projection of every declared assertion, including unguarded ones."""
    contracts = (input.get("objective") or {}).get("assertions", [])
    if not contracts:
        return []
    cells = _assertion_slots(input["evidence"])
    rows = []
    for task in input["task_ids"]:
        for repetition in range(input["repetitions"]):
            slot = cells.get((input["candidate_id"], task, repetition), [])
            cell = slot[0] if len(slot) == 1 else None
            values = {item["id"]: item for item in (cell or {}).get("assertions") or []}
            rows.append(
                {
                    "task_id": task,
                    "repetition": repetition,
                    "trial_status": cell["status"] if cell else None,
                    "values": [
                        {
                            **values[contract["id"]],
                            "evidenceRefs": list(values[contract["id"]]["evidenceRefs"]),
                        }
                        if contract["id"] in values
                        else {
                            "id": contract["id"],
                            "schemaDigest": contract["digest"],
                            "status": "invalid" if len(slot) > 1 else "missing",
                            "evidenceRefs": [],
                            "reason": "duplicate evidence in frozen task/repetition scope"
                            if len(slot) > 1
                            else "no independent assertion observation",
                        }
                        for contract in contracts
                    ],
                }
            )
    return rows
