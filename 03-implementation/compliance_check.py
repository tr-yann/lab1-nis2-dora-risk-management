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
    "missing_cloudtrail": {
        "iso27001": ["A.8.15", "A.8.16"],
        "nist_csf": ["DE.CM-01", "DE.AE-02"],
        "nis2_art21": ["21(2)(b)"],
        "dora": ["Art.10"],
        "description": "CloudTrail logging is disabled (Detection Risk)"
    }
}

def analyze_terraform_state(filepath: str) -> list:
    """Parses Terraform state and finds non-compliant resources."""
    findings = []
    try:
        with open(filepath, 'r') as f:
            state = json.load(f)
    except FileNotFoundError:
        print(f"Error: {filepath} not found.")
        return findings

    # Simple parser looking at resources in the state file
    for resource in state.get("resources", []):
        r_type = resource.get("type")
        
        if r_type == "aws_s3_bucket":
            # Check for public ACL
            for inst in resource.get("instances", []):
                attrs = inst.get("attributes", {})
                if attrs.get("acl") in ["public-read", "public-read-write"]:
                    findings.append({
                        "resource": resource.get("name"),
                        "issue": "public_s3_bucket",
                        "detail": f"ACL is set to {attrs.get('acl')}"
                    })
                
                # Check for encryption
                if not attrs.get("server_side_encryption_configuration"):
                    findings.append({
                        "resource": resource.get("name"),
                        "issue": "unencrypted_storage",
                        "detail": "No encryption configuration block found"
                    })

    # Check for missing CloudTrail globally
    has_cloudtrail = any(r.get("type") == "aws_cloudtrail" for r in state.get("resources", []))
    if not has_cloudtrail:
        findings.append({
            "resource": "GLOBAL",
            "issue": "missing_cloudtrail",
            "detail": "No aws_cloudtrail resource exists in the environment"
        })

    return findings

def map_to_risks(findings: list, risk_filepath: str) -> list:
    """Matches technical findings to the GRC risk register."""
    with open(risk_filepath, 'r') as f:
        risk_data = yaml.safe_load(f)

    risks = risk_data.get("risks", [])
    mapped_findings = []

    for finding in findings:
        control_info = CONTROL_MAP.get(finding["issue"], {})
        
        # Find if this control is referenced in any risk
        related_risks = []
        for risk in risks:
            risk_controls = risk.get("controls", {})
            # Flatten all controls for this risk into one list
            all_risk_controls = []
            for framework_list in risk_controls.values():
                all_risk_controls.extend(framework_list)
            
            # If the ISO 27001 control from our finding is in the risk, link them
            for iso_ctrl in control_info.get("iso27001", []):
                if iso_ctrl in all_risk_controls:
                    related_risks.append(f"{risk['id']} ({risk['title']})")
                    break # Move to next risk

        finding["frameworks"] = control_info
        finding["related_risks"] = related_risks
        mapped_findings.append(finding)

    return mapped_findings

def generate_report(findings: list, output_path: str):
    """Generates the executive GRC report."""
    lines = ["# Automated Compliance Gap Report\n"]
    
    if not findings:
        lines.append("✅ **No findings.** The infrastructure is compliant with the baseline checks.")
    else:
        lines.append(f"⚠️ **{len(findings)} findings detected.**\n")
        lines.append("## Detailed Findings & Risk Mapping\n")
        
        for f in findings:
            fw = f.get("frameworks", {})
            lines.append(f"### Resource: `{f['resource']}`")
            lines.append(f"**Issue:** {fw.get('description')} ({f['detail']})")
            lines.append(f"- **ISO 27001:** {', '.join(fw.get('iso27001', []))}")
            lines.append(f"- **NIST CSF 2.0:** {', '.join(fw.get('nist_csf', []))}")
            lines.append(f"- **NIS2 Art.21:** {', '.join(fw.get('nis2_art21', []))}")
            lines.append(f"- **DORA:** {', '.join(fw.get('dora', []))}")
            
            if f["related_risks"]:
                lines.append(f"\n**Associated Register Risks:**")
                for r in f["related_risks"]:
                    lines.append(f"- 🔴 {r}")
            lines.append("\n---\n")

    with open(output_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"Report generated: {output_path}")

if __name__ == "__main__":
    tf_state_file = "03-implementation/dummy_terraform.tfstate"
    risk_register_file = "03-implementation/risk_register.yaml"
    report_file = "03-implementation/gap_report.md"

    print("Starting compliance scan...")
    raw_findings = analyze_terraform_state(tf_state_file)
    mapped_findings = map_to_risks(raw_findings, risk_register_file)
    generate_report(mapped_findings, report_file)