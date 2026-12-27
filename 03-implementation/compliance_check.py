import json
import yaml
import sys
from pathlib import Path

# --- 1. Define what Terraform misconfigurations map to in our frameworks ---
# This maps the technical finding to the governance frameworks.
CONTROL_MAP = {
    "public_s3_bucket": {
        "iso27001": ["A.8.12", "A.8.24"],
        "nist_csf": ["PR.DS-05", "PR.PS-01"],
        "nis2_art21": ["21(2)(h)"],
        "dora": ["Art.9"],
        "description": "Publicly accessible S3 bucket (Data Leakage Risk)"
    },
    "unencrypted_storage": {
        "iso27001": ["A.8.24"],
        "nist_csf": ["PR.DS-02"],
        "nis2_art21": ["21(2)(h)"],
        "dora": ["Art.9"],
        "description": "Storage lacks server-side encryption (Cryptography Risk)"
    },
    "public_access_not_blocked": {
        "iso27001": ["A.8.12", "A.8.24"],
        "nist_csf": ["PR.DS-05"],
        "nis2_art21": ["21(2)(h)"],
        "dora": ["Art.9"],
        "description": "S3 Block Public Access controls are not all enabled"
    },
    "missing_cloudtrail": {
        "iso27001": ["A.8.15", "A.8.16"],
        "nist_csf": ["DE.CM-01", "DE.AE-02"],
        "nis2_art21": ["21(2)(b)"],
        "dora": ["Art.10"],
        "description": "CloudTrail logging is disabled (Detection Risk)"
    }
}

def analyze_terraform_state(filepath: str) -> list:
    """Parse Terraform state and identify selected baseline control gaps."""
    findings = []
    state_path = Path(filepath)
    if not state_path.is_file():
        raise FileNotFoundError(f"Terraform state file not found: {state_path}")
    with state_path.open(encoding="utf-8") as f:
        state = json.load(f)
    if not isinstance(state, dict) or not isinstance(state.get("resources"), list):
        raise ValueError("Terraform state must be a JSON object with a resources list.")

    # Simple parser looking at resources in the state file
    for resource in state["resources"]:
        if not isinstance(resource, dict):
            raise ValueError("Terraform state contains a malformed resource entry.")
        r_type = resource.get("type")
        instances = resource.get("instances", [])
        if not isinstance(instances, list):
            raise ValueError("Terraform resource instances must be a list.")

        for instance in instances:
            if not isinstance(instance, dict):
                raise ValueError("Terraform state contains a malformed instance entry.")
            attrs = instance.get("attributes", {})
            if not isinstance(attrs, dict):
                raise ValueError("Terraform instance attributes must be an object.")

            if r_type == "aws_s3_bucket":
                if attrs.get("acl") in ("public-read", "public-read-write"):
                    findings.append({
                        "resource": resource.get("name", "<unnamed>"),
                        "issue": "public_s3_bucket",
                        "detail": f"ACL is set to {attrs.get('acl')}"
                    })
                if not attrs.get("server_side_encryption_configuration"):
                    findings.append({
                        "resource": resource.get("name", "<unnamed>"),
                        "issue": "unencrypted_storage",
                        "detail": "No encryption configuration block found"
                    })

            if r_type == "aws_s3_bucket_public_access_block":
                required_flags = (
                    "block_public_acls",
                    "block_public_policy",
                    "ignore_public_acls",
                    "restrict_public_buckets",
                )
                missing_flags = [flag for flag in required_flags if attrs.get(flag) is not True]
                if missing_flags:
                    findings.append({
                        "resource": resource.get("name", "<unnamed>"),
                        "issue": "public_access_not_blocked",
                        "detail": "Missing or disabled controls: " + ", ".join(missing_flags)
                    })

    # Check for missing CloudTrail globally
    cloudtrail_enabled = any(
        instance.get("attributes", {}).get("enable_logging") is True
        for resource in state["resources"]
        if resource.get("type") == "aws_cloudtrail"
        for instance in resource.get("instances", [])
    )
    if not cloudtrail_enabled:
        findings.append({
            "resource": "GLOBAL",
            "issue": "missing_cloudtrail",
            "detail": "No aws_cloudtrail resource exists in the environment"
        })

    return findings

def map_to_risks(findings: list, risk_filepath: str) -> list:
    """Matches technical findings to the GRC risk register."""
    risk_path = Path(risk_filepath)
    if not risk_path.is_file():
        raise FileNotFoundError(f"Risk register not found: {risk_path}")
    with risk_path.open(encoding="utf-8") as f:
        risk_data = yaml.safe_load(f)
    if not isinstance(risk_data, dict) or not isinstance(risk_data.get("risks"), list):
        raise ValueError("Risk register must contain a risks list.")

    risks = risk_data.get("risks", [])
    mapped_findings = []

    if not isinstance(findings, list):
        raise ValueError("findings must be a list.")
    for finding in findings:
        if not isinstance(finding, dict) or finding.get("issue") not in CONTROL_MAP:
            raise ValueError("Each finding must be an object with a supported issue.")
        control_info = CONTROL_MAP[finding["issue"]]
        
        # Find if this control is referenced in any risk
        related_risks = []
        for risk in risks:
            if not isinstance(risk, dict) or not risk.get("id") or not risk.get("title"):
                raise ValueError("Each risk must contain id and title fields.")
            risk_controls = risk.get("controls", {})
            if not isinstance(risk_controls, dict):
                raise ValueError("Risk controls must be an object.")
            # Validate every framework mapping, but compare ISO controls only
            # with the ISO 27001 register field to avoid cross-framework collisions.
            iso_controls = risk_controls.get("iso27001", [])
            for framework_list in risk_controls.values():
                if not isinstance(framework_list, list):
                    raise ValueError("Each framework control mapping must be a list.")
            if not all(isinstance(control, str) for control in iso_controls):
                raise ValueError("ISO 27001 control mappings must contain strings.")

            for iso_ctrl in control_info.get("iso27001", []):
                if iso_ctrl in iso_controls:
                    related_risks.append(f"{risk['id']} ({risk['title']})")
                    break

        finding["frameworks"] = control_info
        finding["related_risks"] = related_risks
        mapped_findings.append(finding)

    return mapped_findings

def _escape_markdown(value) -> str:
    """Escape untrusted state/register values before inserting them into Markdown."""
    text = str(value).replace("\\r", " ").replace("\\n", " ")
    for character in ("\\\\", "`", "*", "_", "{", "}", "[", "]", "(", ")", "#", "+", "-", ".", "!", "|", "<", ">"):
        text = text.replace(character, "\\\\" + character)
    return text


def generate_report(findings: list, output_path: str):
    """Generates the executive GRC report."""
    lines = ["# Selected Baseline Control Findings\n"]
    
    if not findings:
        lines.append("**No findings against the limited baseline checks.** This is not proof of overall regulatory or security compliance.")
    else:
        lines.append(f"⚠️ **{len(findings)} findings detected.**\n")
        lines.append("## Detailed Findings & Risk Mapping\n")
        
        for f in findings:
            fw = f.get("frameworks", {})
            lines.append(f"### Resource: {_escape_markdown(f['resource'])}")
            lines.append(f"**Issue:** {_escape_markdown(fw.get('description'))} ({_escape_markdown(f['detail'])})")
            lines.append(f"- **ISO 27001:** {', '.join(fw.get('iso27001', []))}")
            lines.append(f"- **NIST CSF 2.0:** {', '.join(fw.get('nist_csf', []))}")
            lines.append(f"- **NIS2 Art.21:** {', '.join(fw.get('nis2_art21', []))}")
            lines.append(f"- **DORA:** {', '.join(fw.get('dora', []))}")
            
            if f["related_risks"]:
                lines.append(f"\n**Associated Register Risks:**")
                for r in f["related_risks"]:
                    lines.append(f"- {_escape_markdown(r)}")
            lines.append("\n---\n")

    with open(output_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"Report generated: {output_path}")

if __name__ == "__main__":
    implementation_dir = Path(__file__).resolve().parent
    tf_state_file = implementation_dir / "fixtures" / "dummy_terraform_state.json"
    risk_register_file = implementation_dir / "risk_register.yaml"
    report_file = implementation_dir / "gap_report.md"

    print("Starting selected baseline control checks...")
    raw_findings = analyze_terraform_state(tf_state_file)
    mapped_findings = map_to_risks(raw_findings, risk_register_file)
    generate_report(mapped_findings, report_file)