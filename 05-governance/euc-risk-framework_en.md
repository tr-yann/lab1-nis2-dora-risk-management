[🇫🇷 Lire en Français](euc-risk-framework_fr.md) | 🇬🇧 English Version

# End User Computing (EUC) Governance Framework

## 1. What is an EUC?
End User Computing (EUC) refers to applications and tools developed by business users outside of the IT department. Examples include:
- Excel spreadsheets with complex VBA macros (used for financial modeling).
- Microsoft Access databases.
- Low-code applications (Power Apps, Power Automate).
- Scripts (Python, PowerShell) used for data processing.

## 2. The Risk
Under DORA, financial institutions must govern all ICT risks, including Shadow IT. An unmanaged Excel macro can contain a logical error that causes a massive financial loss, or a security flaw that leaks sensitive data. 

## 3. The EUC Governance Lifecycle

### Step 1: Inventory and Discovery
- **Action:** Conduct a census of all EUC tools. Do not rely on IT; ask the business units directly.
- **Output:** An inventory register containing the tool name, owner, department, and business criticality.

### Step 2: Classification (Risk Tiering)
Not all Excel files are equal. We classify them based on impact:
- **Tier 1 (Critical):** Directly impacts financial reporting, regulatory compliance, or client money. Requires strict IT controls.
- **Tier 2 (Important):** Supports internal decision-making. Requires periodic review.
- **Tier 3 (Low):** Local team management. Standard data protection applies.

### Step 3: Controls and Remediation
For Tier 1 EUCs, the following controls are mandatory:
- **Access Control:** The file must be stored on a secure, governed server (SharePoint/OneDrive), not a local desktop.
- **Version Control:** No more "Budget_v3_FINAL_v2.xlsx". A formal versioning system is required.
- **Data Integrity:** The macro logic must be peer-reviewed by a second developer.
- **Business Continuity:** A documented manual workaround if the macro fails.

### Step 4: KPI/KRI Reporting
- **KPI:** Percentage of Tier 1 EUCs that have been inventoried.
- **KRI:** Number of Tier 1 EUCs without a peer-reviewed logic check.
