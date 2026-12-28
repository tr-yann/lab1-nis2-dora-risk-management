"""Risk-register governance assurance for the Lab 1 synthetic case study."""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from datetime import date
import yaml


TREATMENTS = {"avoid", "reduce", "transfer", "accept"}


@dataclass(frozen=True)
class RiskGovernanceResult:
    risk_id: str
    title: str
    owner: str
    treatment: str
    inherent_score: int
    residual_score: int
    appetite_status: str
    control_count: int
    framework_coverage: tuple[str, ...]


def assess_risk_register(
    filepath: str, risk_appetite: int = 8, as_of: date | None = None
) -> list[RiskGovernanceResult]:
    """Validate register integrity and classify residual exposure against appetite.

    Scores are the supplied qualitative 1-5 likelihood x impact convention.
    They are not calibrated loss estimates or a substitute for EBIOS RM.
    """
    if isinstance(risk_appetite, bool) or not isinstance(risk_appetite, int) or not 1 <= risk_appetite <= 25:
        raise ValueError("risk_appetite must be an integer from 1 to 25")
    if as_of is not None and not isinstance(as_of, date):
        raise ValueError("as_of must be a date")
    assessment_date = as_of or date.today()
    path = Path(filepath)
    if not path.is_file():
        raise FileNotFoundError(f"Risk register not found: {path}")
    with path.open(encoding="utf-8") as stream:
        payload = yaml.safe_load(stream)
    if not isinstance(payload, dict) or not isinstance(payload.get("risks"), list) or not payload["risks"]:
        raise ValueError("Risk register must contain a non-empty risks list")

    results: list[RiskGovernanceResult] = []
    seen: set[str] = set()
    required_text = ("id", "title", "threat_source", "threat_type", "asset", "owner")
    for row in payload["risks"]:
        if not isinstance(row, dict):
            raise ValueError("Each risk must be an object")
        for field in required_text:
            if not isinstance(row.get(field), str) or not row[field].strip():
                raise ValueError(f"Risk field {field} must be a non-empty string")
        risk_id = row["id"]
        if risk_id in seen:
            raise ValueError(f"Duplicate risk identifier: {risk_id}")
        seen.add(risk_id)

        for field in ("likelihood", "impact", "risk_level", "residual_risk"):
            value = row.get(field)
            if isinstance(value, bool) or not isinstance(value, int):
                raise ValueError(f"{risk_id}: {field} must be an integer")
        if not 1 <= row["likelihood"] <= 5 or not 1 <= row["impact"] <= 5:
            raise ValueError(f"{risk_id}: likelihood and impact must be from 1 to 5")
        inherent = row["likelihood"] * row["impact"]
        if row["risk_level"] != inherent:
            raise ValueError(f"{risk_id}: risk_level must equal likelihood multiplied by impact")
        if not 0 <= row["residual_risk"] <= inherent:
            raise ValueError(f"{risk_id}: residual_risk must be between 0 and inherent risk")
        treatment = row.get("treatment")
        if not isinstance(treatment, str) or treatment not in TREATMENTS:
            raise ValueError(f"{risk_id}: unsupported treatment decision")
        if treatment == "accept":
            acceptance = row.get("risk_acceptance")
            if not isinstance(acceptance, dict):
                raise ValueError(f"{risk_id}: accepted risk requires a risk_acceptance record")
            for field in ("authority", "rationale", "scope", "expires_on"):
                if not isinstance(acceptance.get(field), str) or not acceptance[field].strip():
                    raise ValueError(f"{risk_id}: accepted risk requires {field}")
            try:
                expiry = date.fromisoformat(acceptance["expires_on"])
            except ValueError as exc:
                raise ValueError(f"{risk_id}: expires_on must be an ISO date") from exc
            if expiry <= assessment_date:
                raise ValueError(f"{risk_id}: risk acceptance is expired or due for review")

        controls = row.get("controls")
        if not isinstance(controls, dict) or not controls:
            raise ValueError(f"{risk_id}: controls must be a non-empty framework mapping")
        control_count = 0
        frameworks: list[str] = []
        for framework, references in controls.items():
            if not isinstance(framework, str) or not framework.strip():
                raise ValueError(f"{risk_id}: framework names must be non-empty strings")
            if not isinstance(references, list) or not references or not all(
                isinstance(reference, str) and reference.strip() for reference in references
            ):
                raise ValueError(f"{risk_id}: {framework} controls must be a non-empty string list")
            control_count += len(references)
            frameworks.append(framework)

        results.append(RiskGovernanceResult(
            risk_id=risk_id,
            title=row["title"],
            owner=row["owner"],
            treatment=treatment,
            inherent_score=inherent,
            residual_score=row["residual_risk"],
            appetite_status="above_appetite" if row["residual_risk"] > risk_appetite else "within_appetite",
            control_count=control_count,
            framework_coverage=tuple(sorted(frameworks)),
        ))
    return results


def summarise_risk_governance(results: list[RiskGovernanceResult]) -> dict[str, int]:
    """Return portfolio-level counts without hiding individual risk ownership."""
    if not results:
        raise ValueError("at least one validated risk result is required")
    if len({item.risk_id for item in results}) != len(results):
        raise ValueError("risk result identifiers must be unique")
    return {
        "total_risks": len(results),
        "above_appetite": sum(item.appetite_status == "above_appetite" for item in results),
        "within_appetite": sum(item.appetite_status == "within_appetite" for item in results),
        "accepted_risks": sum(item.treatment == "accept" for item in results),
        "transferred_risks": sum(item.treatment == "transfer" for item in results),
    }
