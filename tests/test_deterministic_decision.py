import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "03-implementation"))
from deterministic_decision import evaluate_decision


POLICY = {
    "policy_id": "vendor-onboarding",
    "version": "2.1.0",
    "rules": [
        {"id": "R-001", "priority": 100, "mandatory": True,
         "conditions": {"sanctions_match": True}, "outcome": "REJECT",
         "rationale": "A verified sanctions match is a mandatory stop."},
        {"id": "R-010", "priority": 50, "mandatory": False,
         "conditions": {"security_review": "passed"}, "outcome": "APPROVE",
         "rationale": "The security review passed."},
        {"id": "R-020", "priority": 40, "mandatory": False,
         "conditions": {"security_review": "pending"}, "outcome": "REVIEW",
         "rationale": "The security review remains pending."},
    ],
}
CASE = {
    "subject_id": "VENDOR-1001",
    "evaluated_at": "2026-12-28T10:00:00Z",
    "facts": {"sanctions_match": False, "security_review": "passed"},
}


def test_decision_is_deterministic_and_has_policy_and_decision_digests():
    first = evaluate_decision(POLICY, CASE)
    second = evaluate_decision(POLICY, CASE)
    assert first == second
    assert first["decision"] == "APPROVE"
    assert first["selected_rule_ids"] == ["R-010"]
    assert len(first["policy_sha256"]) == 64
    assert len(first["decision_sha256"]) == 64


def test_mandatory_rule_overrides_lower_priority_approval():
    result = evaluate_decision(POLICY, {**CASE, "facts": {"sanctions_match": True, "security_review": "passed"}})
    assert result["decision"] == "REJECT"
    assert result["selected_rule_ids"] == ["R-001"]


def test_no_rule_match_defaults_to_review():
    result = evaluate_decision(POLICY, {**CASE, "facts": {"sanctions_match": False, "security_review": "unknown"}})
    assert result["decision"] == "REVIEW"
    assert result["decision_reason"] == "NO_RULE_MATCH_DEFAULT_REVIEW"


def test_missing_fact_is_visible_in_trace():
    result = evaluate_decision(POLICY, {**CASE, "facts": {"sanctions_match": False}})
    assert result["decision"] == "REVIEW"
    assert any("security_review" in item["missing_facts"] for item in result["evaluated_rules"])


def test_equal_priority_conflict_defaults_to_review():
    policy = {**POLICY, "rules": [
        {"id": "A", "priority": 10, "mandatory": False, "conditions": {"x": 1}, "outcome": "APPROVE", "rationale": "A"},
        {"id": "B", "priority": 10, "mandatory": False, "conditions": {"x": 1}, "outcome": "REJECT", "rationale": "B"},
    ]}
    result = evaluate_decision(policy, {**CASE, "facts": {"x": 1}})
    assert result["decision"] == "REVIEW"
    assert result["conflict_detected"] is True


def test_time_bound_override_is_audited():
    override = {
        "actor": "case-manager", "approver": "risk-director", "reason": "Documented exceptional business continuity need",
        "timestamp": "2026-12-28T09:00:00Z", "expires_at": "2026-12-29T09:00:00Z", "outcome": "REVIEW",
    }
    result = evaluate_decision(POLICY, CASE, override)
    assert result["decision"] == "REVIEW"
    assert result["decision_reason"] == "AUTHORISED_TIME_BOUND_OVERRIDE"
    assert result["override"]["approver"] == "risk-director"


def test_mandatory_rule_cannot_be_overridden():
    override = {
        "actor": "case-manager", "approver": "risk-director", "reason": "Attempt to bypass mandatory rule",
        "timestamp": "2026-12-28T09:00:00Z", "expires_at": "2026-12-29T09:00:00Z", "outcome": "APPROVE",
    }
    case = {**CASE, "facts": {"sanctions_match": True, "security_review": "passed"}}
    with pytest.raises(ValueError, match="mandatory rule"):
        evaluate_decision(POLICY, case, override)


def test_expired_override_is_rejected():
    override = {
        "actor": "case-manager", "approver": "risk-director", "reason": "Expired exception",
        "timestamp": "2026-12-27T09:00:00Z", "expires_at": "2026-12-28T09:00:00Z", "outcome": "REVIEW",
    }
    with pytest.raises(ValueError, match="active"):
        evaluate_decision(POLICY, CASE, override)


def test_duplicate_rule_ids_are_rejected():
    policy = {**POLICY, "rules": [POLICY["rules"][0], POLICY["rules"][0]]}
    with pytest.raises(ValueError, match="unique"):
        evaluate_decision(policy, CASE)


def test_rule_conditions_cannot_use_expression_objects():
    policy = {**POLICY, "rules": [{**POLICY["rules"][0], "conditions": {"score": {"gte": 5}}}]}
    with pytest.raises(ValueError, match="exact scalar equality"):
        evaluate_decision(policy, CASE)


def test_conflicting_mandatory_rules_default_to_review_regardless_of_priority():
    policy = {**POLICY, "rules": [
        {"id": "MANDATORY-REJECT", "priority": 100, "mandatory": True,
         "conditions": {"x": 1}, "outcome": "REJECT", "rationale": "Mandatory stop."},
        {"id": "MANDATORY-APPROVE", "priority": 10, "mandatory": True,
         "conditions": {"x": 1}, "outcome": "APPROVE", "rationale": "Conflicting mandatory rule."},
    ]}
    result = evaluate_decision(policy, {**CASE, "facts": {"x": 1}})
    assert result["decision"] == "REVIEW"
    assert result["decision_reason"] == "CONFLICTING_MANDATORY_RULES_DEFAULT_REVIEW"
    assert result["conflict_detected"] is True


def test_rejects_non_string_outcome_types():
    policy = {**POLICY, "rules": [{**POLICY["rules"][0], "outcome": ["APPROVE"]}]}
    with pytest.raises(ValueError, match="unsupported outcome"):
        evaluate_decision(policy, CASE)
