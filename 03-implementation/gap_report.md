# Automated Compliance Gap Report

⚠️ **4 findings detected.**

## Detailed Findings & Risk Mapping

### Resource: `client_data_bucket`
**Issue:** Publicly accessible S3 bucket (Data Leakage Risk) (ACL is set to public-read)
- **ISO 27001:** A.8.12, A.8.24
- **NIST CSF 2.0:** PR.DS-05, PR.PS-01
- **NIS2 Art.21:** 21(2)(h)
- **DORA:** Art.9

**Associated Register Risks:**
- 🔴 RISK-002 (Privileged access misuse by internal administrator)
- 🔴 RISK-004 (Cloud misconfiguration exposing public S3 storage)
- 🔴 RISK-011 (GDPR data breach via unencrypted client data transfer)
- 🔴 RISK-012 (Insider data exfiltration (client financial portfolios))
- 🔴 RISK-027 (Deprecated cryptographic algorithms in use)
- 🔴 RISK-028 (Improper key management (hardcoded secrets))

---

### Resource: `client_data_bucket`
**Issue:** Storage lacks server-side encryption (Cryptography Risk) (No encryption configuration block found)
- **ISO 27001:** A.8.24
- **NIST CSF 2.0:** PR.DS-02
- **NIS2 Art.21:** 21(2)(h)
- **DORA:** Art.9

**Associated Register Risks:**
- 🔴 RISK-004 (Cloud misconfiguration exposing public S3 storage)
- 🔴 RISK-011 (GDPR data breach via unencrypted client data transfer)
- 🔴 RISK-027 (Deprecated cryptographic algorithms in use)
- 🔴 RISK-028 (Improper key management (hardcoded secrets))

---

### Resource: `backup_bucket`
**Issue:** Storage lacks server-side encryption (Cryptography Risk) (No encryption configuration block found)
- **ISO 27001:** A.8.24
- **NIST CSF 2.0:** PR.DS-02
- **NIS2 Art.21:** 21(2)(h)
- **DORA:** Art.9

**Associated Register Risks:**
- 🔴 RISK-004 (Cloud misconfiguration exposing public S3 storage)
- 🔴 RISK-011 (GDPR data breach via unencrypted client data transfer)
- 🔴 RISK-027 (Deprecated cryptographic algorithms in use)
- 🔴 RISK-028 (Improper key management (hardcoded secrets))

---

### Resource: `GLOBAL`
**Issue:** CloudTrail logging is disabled (Detection Risk) (No aws_cloudtrail resource exists in the environment)
- **ISO 27001:** A.8.15, A.8.16
- **NIST CSF 2.0:** DE.CM-01, DE.AE-02
- **NIS2 Art.21:** 21(2)(b)
- **DORA:** Art.10

**Associated Register Risks:**
- 🔴 RISK-001 (Unauthorized access to client investment data)
- 🔴 RISK-002 (Privileged access misuse by internal administrator)
- 🔴 RISK-010 (Logging gaps preventing incident detection)
- 🔴 RISK-012 (Insider data exfiltration (client financial portfolios))

---


