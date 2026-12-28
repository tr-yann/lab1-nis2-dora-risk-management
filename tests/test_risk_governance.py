from datetime import date
from pathlib import Path

import pytest
import yaml

from risk_governance import assess_risk_register, summarise_risk_governance


def valid_risk(**updates):
    row = {
        "id": "R-001",
        "title": "Cloud data exposure",
        "threat_source": "External attacker",
        "threat_type": "intentional",
        "asset": "Customer data",
        "likelihood": 4,
        "impact": 5,
        "risk_level": 20,
        "owner": "CISO",
        "treatment": "reduce",
        "controls": {"iso27001": ["A.8.12"], "dora": ["Art.9"]},
        "residual_risk": 10,
    }
    row.update(updates)
    return row


def write_register(tmp_path: Path, risks):
    path = tmp_path / "risks.yaml"
    path.write_text(yaml.safe_dump({"risks": risks}), encoding="utf-8")
    return str(path)


def test_risk_register_scores_and_appetite_are_reconciled(tmp_path):
    results = assess_risk_register(write_register(tmp_path, [valid_risk()]), risk_appetite=8)
    assert results[0].inherent_score == 20
    assert results[0].residual_score == 10
    assert results[0].appetite_status == "above_appetite"
    assert results[0].control_count == 2
    assert summarise_risk_governance(results)["above_appetite"] == 1


def test_inconsistent_inherent_score_is_rejected(tmp_path):
    with pytest.raises(ValueError, match="likelihood multiplied by impact"):
        assess_risk_register(write_register(tmp_path, [valid_risk(risk_level=19)]))


def test_residual_risk_cannot_exceed_inherent_risk(tmp_path):
    with pytest.raises(ValueError, match="between 0 and inherent risk"):
        assess_risk_register(write_register(tmp_path, [valid_risk(residual_risk=21)]))


def test_duplicate_ids_and_invalid_treatments_are_rejected(tmp_path):
    with pytest.raises(ValueError, match="Duplicate risk identifier"):
        assess_risk_register(write_register(tmp_path, [valid_risk(), valid_risk()]))
    with pytest.raises(ValueError, match="unsupported treatment"):
        assess_risk_register(write_register(tmp_path, [valid_risk(treatment="ignore")]))


def test_accepted_risk_requires_authority_scope_rationale_and_expiry(tmp_path):
    with pytest.raises(ValueError, match="risk_acceptance record"):
        assess_risk_register(write_register(tmp_path, [valid_risk(treatment="accept")]))
    accepted = {
        "authority": "Risk Committee",
        "rationale": "Temporary exception pending replacement.",
        "scope": "Legacy reporting platform",
        "expires_on": "2099-12-31",
    }
    results = assess_risk_register(
        write_register(tmp_path, [valid_risk(treatment="accept", risk_acceptance=accepted)])
    )
    assert results[0].treatment == "accept"


def test_invalid_control_mapping_and_appetite_are_rejected(tmp_path):
    with pytest.raises(ValueError, match="non-empty string list"):
        assess_risk_register(write_register(tmp_path, [valid_risk(controls={"iso27001": "A.8.12"})]))
    with pytest.raises(ValueError, match="risk_appetite"):
        assess_risk_register(write_register(tmp_path, [valid_risk()]), risk_appetite=0)


def test_portfolio_summary_requires_unique_validated_results(tmp_path):
    results = assess_risk_register(write_register(tmp_path, [valid_risk()]))
    assert summarise_risk_governance(results) == {
        "total_risks": 1,
        "above_appetite": 1,
        "within_appetite": 0,
        "accepted_risks": 0,
        "transferred_risks": 0,
    }
    with pytest.raises(ValueError, match="at least one"):
        summarise_risk_governance([])


def test_repository_risk_register_passes_governance_integrity_checks():
    register = Path(__file__).parents[1] / "03-implementation" / "risk_register.yaml"
    results = assess_risk_register(str(register), risk_appetite=8, as_of=date(2026, 12, 28))
    summary = summarise_risk_governance(results)
    assert summary["total_risks"] == 30
    assert summary["above_appetite"] + summary["within_appetite"] == 30
