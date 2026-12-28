[Lire en Français](retrospective_fr.md) | English Version

# Retrospective: Lab 1

## What Worked Well
- **EBIOS RM + ISO 27005 Integration:** Using EBIOS RM as the primary method provided a clear workshop structure, while ISO 27005 terminology kept it internationally defensible.
- **Automated control example:** The Python script illustrates how selected risk-register fields can be checked against structured Infrastructure as Code data. It is a limited validation aid, not an automated GRC system or proof of regulatory compliance.
- **Cross-framework mapping:** Mapping selected risks to ISO 27001, NIST CSF 2.0, NIS2 and DORA illustrates how overlapping control themes can be analysed. Applicability and duplication must be assessed against the entity's actual regulatory scope.

## What I Would Do Differently
- **Asset Inventory First:** EBIOS RM assumes you already have an asset inventory. I should have built the asset inventory before drafting the risk scenarios.
- **Real Terraform State:** The Python script was tested against a dummy `.tfstate` file. Testing against a real AWS environment would provide more realistic edge cases for the parser.

## Residual Risks
- Risk scoring is still subjective (qualitative). A quantitative model (like FAIR) could be applied in the future.
- The third-party risk register is a template, not populated with real contracts.
- NIS2/DORA reporting timelines have not yet been tested via tabletop exercise (will be addressed in Lab 3).

## Next Steps
- Proceed to **Lab 2: Multi-Framework Baseline Cloud Landing Zone** to put in place the actual technical guardrails (Terraform) that this risk register demands.


