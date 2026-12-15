import json
from pathlib import Path

from  importlib.util import spec_from_file_location, module_from_spec

MODULE_PATH = Path(__file__).parents[1] / "03-implementation" / "compliance_check.py"
SPEC = spec_from_file_location("compliance_check", MODULE_PATH)
MODULE = module_from_spec(SPEC)
assert SPEC and SPEC.loader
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

    assert "public_s3_bucket" in issues
    assert "unencrypted_storage" in issues
    assert "missing_cloudtrail" in issues


def test_reports_no_missing_cloudtrail_when_resource_exists(tmp_path):
    path = tmp_path / "terraform.tfstate"
    path.write_text(json.dumps({"resources": [{"type": "aws_cloudtrail"}]}), encoding="utf-8")

    findings = MODULE.analyze_terraform_state(str(path))

    assert all(finding["issue"] != "missing_cloudtrail" for finding in findings)
