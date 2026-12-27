import json
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

MODULE_PATH = Path(__file__).parents[1] / "03-implementation" / "compliance_check.py"
SPEC = spec_from_file_location("compliance_check", MODULE_PATH)
assert SPEC and SPEC.loader
MODULE = module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_detects_public_bucket_and_missing_cloudtrail(tmp_path):
    state = {
        "resources": [{
            "type": "aws_s3_bucket",
            "name": "evidence",
            "instances": [{"attributes": {
                "acl": "public-read",
                "server_side_encryption_configuration": None
            }}]
        }]
    }
    path = tmp_path / "terraform.tfstate"
    path.write_text(json.dumps(state), encoding="utf-8")

    findings = MODULE.analyze_terraform_state(str(path))
    issues = {finding["issue"] for finding in findings}

    assert {"public_s3_bucket", "unencrypted_storage", "missing_cloudtrail"} <= issues


def test_detects_cloudtrail_resource_with_logging_disabled(tmp_path):
    path = tmp_path / "terraform.tfstate"
    path.write_text(json.dumps({"resources": [{
        "type": "aws_cloudtrail",
        "instances": [{"attributes": {"enable_logging": False}}]
    }]}), encoding="utf-8")

    findings = MODULE.analyze_terraform_state(str(path))

    assert any(finding["issue"] == "missing_cloudtrail" for finding in findings)


def test_accepts_cloudtrail_with_logging_enabled(tmp_path):
    path = tmp_path / "terraform.tfstate"
    path.write_text(json.dumps({"resources": [{
        "type": "aws_cloudtrail",
        "instances": [{"attributes": {"enable_logging": True}}]
    }]}), encoding="utf-8")

    findings = MODULE.analyze_terraform_state(str(path))

    assert all(finding["issue"] != "missing_cloudtrail" for finding in findings)


def test_missing_state_file_fails_closed(tmp_path):
    missing = tmp_path / "missing.tfstate"
    try:
        MODULE.analyze_terraform_state(str(missing))
    except FileNotFoundError:
        pass
    else:
        raise AssertionError("Missing state must not be reported as compliant")


def test_malformed_state_fails_closed(tmp_path):
    path = tmp_path / "invalid.tfstate"
    path.write_text('{"resources": "not-a-list"}', encoding="utf-8")
    try:
        MODULE.analyze_terraform_state(str(path))
    except ValueError:
        pass
    else:
        raise AssertionError("Malformed state must fail validation")


def test_detects_s3_public_access_block_with_disabled_controls(tmp_path):
    state = {"resources": [{
        "type": "aws_s3_bucket_public_access_block",
        "name": "archive",
        "instances": [{"attributes": {
            "block_public_acls": True,
            "block_public_policy": False,
            "ignore_public_acls": True,
            "restrict_public_buckets": True,
        }}],
    }]}
    path = tmp_path / "terraform.tfstate"
    path.write_text(json.dumps(state), encoding="utf-8")

    findings = MODULE.analyze_terraform_state(str(path))

    assert any(
        item["issue"] == "public_access_not_blocked"
        and "block_public_policy" in item["detail"]
        for item in findings
    )


def test_cloudtrail_resource_without_attributes_fails_closed_without_crashing(tmp_path):
    path = tmp_path / "terraform.tfstate"
    path.write_text(json.dumps({"resources": [{
        "type": "aws_cloudtrail",
        "instances": [{}],
    }]}), encoding="utf-8")

    findings = MODULE.analyze_terraform_state(str(path))

    assert any(item["issue"] == "missing_cloudtrail" for item in findings)


def test_risk_register_malformed_control_mapping_fails_closed(tmp_path):
    risk_path = tmp_path / "risks.yaml"
    risk_path.write_text(
        "risks:\n  - id: R-1\n    title: Example\n    controls:\n      iso27001: A.8.12\n",
        encoding="utf-8",
    )
    finding = {"resource": "bucket", "issue": "public_s3_bucket", "detail": "public"}
    try:
        MODULE.map_to_risks([finding], str(risk_path))
    except ValueError:
        pass
    else:
        raise AssertionError("Malformed framework control mapping must fail validation")


def test_risk_mapping_uses_iso_controls_only(tmp_path):
    risk_path = tmp_path / "risks.yaml"
    risk_path.write_text(
        "risks:\n"
        "  - id: R-NIST\n"
        "    title: NIST-only control\n"
        "    controls:\n"
        "      nist_csf:\n"
        "        - A.8.12\n"
        "  - id: R-ISO\n"
        "    title: ISO control\n"
        "    controls:\n"
        "      iso27001:\n"
        "        - A.8.12\n",
        encoding="utf-8",
    )
    finding = {"resource": "bucket", "issue": "public_s3_bucket", "detail": "public"}

    mapped = MODULE.map_to_risks([finding], str(risk_path))

    assert mapped[0]["related_risks"] == ["R-ISO (ISO control)"]


def test_generated_report_escapes_untrusted_markdown_values(tmp_path):
    report_path = tmp_path / "report.md"
    findings = [{
        "resource": "bucket [click](https://example.test)",
        "detail": "<script>alert(1)</script>",
        "frameworks": {
            "description": "Public storage",
            "iso27001": ["A.8.12"],
            "nist_csf": [],
            "nis2_art21": [],
            "dora": [],
        },
        "related_risks": ["R-1 [click](https://example.test)"],
    }]

    MODULE.generate_report(findings, str(report_path))
    report = report_path.read_text(encoding="utf-8")

    assert "[click](" not in report
    assert "<script>" not in report
