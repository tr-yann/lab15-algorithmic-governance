"""Versioned, deterministic rules engine with traceable decision assurance.

This implementation evaluates explicit predicates only. It uses no statistical
or model-based inference and never silently approves an unmatched case.
"""
from __future__ import annotations

import hashlib
import json
from datetime import datetime
from typing import Any

OUTCOMES = {"APPROVE", "REVIEW", "REJECT"}


def _canonical_digest(value: Any) -> str:
    payload = json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def _timestamp(value: Any, field: str) -> datetime:
    if not isinstance(value, str):
        raise ValueError(f"{field} must be an ISO-8601 timestamp.")
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError as exc:
        raise ValueError(f"{field} must be an ISO-8601 timestamp.") from exc
    if parsed.tzinfo is None or parsed.utcoffset() is None:
        raise ValueError(f"{field} must include a timezone.")
    return parsed


def _validate_policy(policy: dict[str, Any]) -> None:
    if not isinstance(policy, dict):
        raise ValueError("policy must be an object.")
    if not isinstance(policy.get("policy_id"), str) or not policy["policy_id"].strip():
        raise ValueError("policy_id is required.")
    if not isinstance(policy.get("version"), str) or not policy["version"].strip():
        raise ValueError("version is required.")
    rules = policy.get("rules")
    if not isinstance(rules, list) or not rules:
        raise ValueError("rules must be a non-empty list.")
    identifiers = set()
    for rule in rules:
        if not isinstance(rule, dict):
            raise ValueError("each rule must be an object.")
        rule_id = rule.get("id")
        if not isinstance(rule_id, str) or not rule_id.strip() or rule_id in identifiers:
            raise ValueError("rule IDs must be unique non-empty strings.")
        identifiers.add(rule_id)
        priority = rule.get("priority")
        if isinstance(priority, bool) or not isinstance(priority, int):
            raise ValueError(f"Rule {rule_id}: priority must be an integer.")
        if not isinstance(rule.get("mandatory"), bool):
            raise ValueError(f"Rule {rule_id}: mandatory must be boolean.")
        if not isinstance(rule.get("outcome"), str) or rule.get("outcome") not in OUTCOMES:
            raise ValueError(f"Rule {rule_id}: unsupported outcome.")
        conditions = rule.get("conditions")
        if not isinstance(conditions, dict) or not conditions:
            raise ValueError(f"Rule {rule_id}: conditions must be a non-empty object.")
        if not isinstance(rule.get("rationale"), str) or not rule["rationale"].strip():
            raise ValueError(f"Rule {rule_id}: rationale is required.")
        if any(isinstance(v, (dict, list)) for v in conditions.values()):
            raise ValueError(f"Rule {rule_id}: conditions must use exact scalar equality only.")


def evaluate_decision(
    policy: dict[str, Any],
    case: dict[str, Any],
    override: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Evaluate exact-match rules and return a reproducible decision/audit trace."""
    _validate_policy(policy)
    if not isinstance(case, dict) or not isinstance(case.get("facts"), dict):
        raise ValueError("case must contain a facts object.")
    if not isinstance(case.get("subject_id"), str) or not case["subject_id"].strip():
        raise ValueError("subject_id is required.")
    evaluated_at = _timestamp(case.get("evaluated_at"), "evaluated_at")

    evaluated = []
    for rule in policy["rules"]:
        missing = [key for key in rule["conditions"] if key not in case["facts"]]
        matched = not missing and all(case["facts"][key] == value for key, value in rule["conditions"].items())
        evaluated.append({
            "rule_id": rule["id"],
            "priority": rule["priority"],
            "mandatory": rule["mandatory"],
            "matched": matched,
            "missing_facts": missing,
            "outcome": rule["outcome"] if matched else None,
            "rationale": rule["rationale"],
        })

    matches = [item for item in evaluated if item["matched"]]
    mandatory = [item for item in matches if item["mandatory"]]
    selected = mandatory or matches
    conflict = False
    if not selected:
        outcome = "REVIEW"
        reason = "NO_RULE_MATCH_DEFAULT_REVIEW"
        selected_ids = []
    elif mandatory:
        mandatory_outcomes = {item["outcome"] for item in mandatory}
        if len(mandatory_outcomes) > 1:
            outcome = "REVIEW"
            reason = "CONFLICTING_MANDATORY_RULES_DEFAULT_REVIEW"
            conflict = True
        else:
            outcome = next(iter(mandatory_outcomes))
            reason = "MANDATORY_RULE"
        selected_ids = sorted(item["rule_id"] for item in mandatory)
    else:
        highest = max(item["priority"] for item in selected)
        finalists = sorted((item for item in selected if item["priority"] == highest), key=lambda x: x["rule_id"])
        outcomes = {item["outcome"] for item in finalists}
        if len(outcomes) > 1:
            outcome = "REVIEW"
            reason = "CONFLICTING_RULES_DEFAULT_REVIEW"
            conflict = True
        else:
            outcome = next(iter(outcomes))
            reason = "HIGHEST_PRIORITY_RULE"
        selected_ids = [item["rule_id"] for item in finalists]

    override_record = None
    if override is not None:
        if not isinstance(override, dict):
            raise ValueError("override must be an object.")
        required = ("actor", "approver", "reason", "timestamp", "expires_at", "outcome")
        if any(not isinstance(override.get(key), str) or not override[key].strip() for key in required):
            raise ValueError("override requires actor, approver, reason, timestamp, expires_at and outcome.")
        if not isinstance(override["outcome"], str) or override["outcome"] not in OUTCOMES:
            raise ValueError("override outcome is unsupported.")
        override_time = _timestamp(override["timestamp"], "override.timestamp")
        expiry = _timestamp(override["expires_at"], "override.expires_at")
        if not override_time <= evaluated_at < expiry:
            raise ValueError("override must be active at evaluated_at and must not be future-dated.")
        if mandatory and override["outcome"] != outcome:
            raise ValueError("mandatory rule outcomes cannot be overridden.")
        override_record = {key: override[key] for key in required}
        if override["outcome"] != outcome:
            outcome = override["outcome"]
            reason = "AUTHORISED_TIME_BOUND_OVERRIDE"

    policy_digest = _canonical_digest(policy)
    trace = {
        "policy_id": policy["policy_id"],
        "policy_version": policy["version"],
        "policy_sha256": policy_digest,
        "subject_id": case["subject_id"],
        "evaluated_at": case["evaluated_at"],
        "facts": case["facts"],
        "evaluated_rules": evaluated,
        "selected_rule_ids": selected_ids,
        "conflict_detected": conflict,
        "decision": outcome,
        "decision_reason": reason,
        "override": override_record,
    }
    trace["decision_sha256"] = _canonical_digest(trace)
    return trace
