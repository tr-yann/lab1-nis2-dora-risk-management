[Lire en Français](euc-risk-framework_fr.md) | English Version

# End User Computing (EUC) Governance Framework

## 1. What is an EUC?
End User Computing (EUC) refers to applications and tools developed or configured by business users outside formal IT delivery processes. Examples include:
- Excel spreadsheets with complex VBA macros used for financial modelling.
- Microsoft Access databases.
- Low-code applications such as Power Apps and Power Automate.
- Python or PowerShell scripts used for business data processing.

## 2. Risk and regulatory context
EUC tools can create operational, security, data-protection and reporting risks when they are not inventoried, owned, tested or maintained. For financial entities within DORA's scope, EUC tools that support ICT services or critical or important functions should be considered within the entity's ICT asset and risk-management arrangements. DORA does not prescribe one universal EUC control set, and this framework should not be read as a claim that every spreadsheet or business script is independently subject to a specific DORA control.

## 3. Risk-based EUC governance lifecycle

### Step 1: Inventory and discovery
- **Action:** Identify EUC tools through business-unit engagement as well as IT discovery. Do not rely on IT inventories alone.
- **Output:** An inventory containing the tool name, accountable owner, business area, purpose, data handled, dependencies and assessed criticality.

### Step 2: Classification
Classify EUC tools according to their business impact, data sensitivity, complexity, change frequency and dependency on critical processes. The following tiers are an illustrative model, not regulatory classifications:
- **Tier 1 (Critical):** Directly supports financial reporting, regulatory obligations, customer funds or a critical business process. Apply stronger governance and independent checks.
- **Tier 2 (Important):** Supports material internal decisions or operational processes. Apply documented ownership, change control and periodic review.
- **Tier 3 (Low):** Supports local team activities with limited impact. Apply proportionate security and data-protection safeguards.

### Step 3: Risk-based controls
For higher-risk EUC tools, consider the following controls according to the assessed risk:
- **Access control:** Store business-critical files in an approved, access-controlled and backed-up repository rather than on unmanaged local devices.
- **Version control:** Maintain version history and an identifiable approval trail for material changes.
- **Data integrity:** Review important formulas, macros and scripts independently, with testing proportionate to impact.
- **Business continuity:** Document a manual workaround or recovery procedure where interruption could affect a material process.
- **Change and ownership:** Assign an accountable business owner and define review, change approval and retirement arrangements.

### Step 4: KPI/KRI reporting
- **KPI:** Percentage of high-risk EUC tools inventoried and assigned an accountable owner.
- **KRI:** Number of high-risk EUC tools operating without a documented review, tested recovery approach or appropriate access controls.

*The tiers, controls and metrics above are a practical governance model. Tailor them to the organisation's risk appetite, applicable obligations and operating context.*
