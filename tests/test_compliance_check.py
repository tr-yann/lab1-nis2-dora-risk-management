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
