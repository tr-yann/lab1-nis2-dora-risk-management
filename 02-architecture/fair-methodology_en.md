[🇫🇷 Lire en Français](fair-methodology_fr.md) | 🇬🇧 English Version

# Quantitative Risk Analysis (FAIR Methodology)

## Why Qualitative Risk is Not Enough
The register in this lab uses qualitative scoring (e.g., Likelihood 3 x Impact 4 = 12). However, Board members and CFOs need to know the financial impact. We use the **FAIR (Factor Analysis of Information Risk)** model to translate technical risks into financial loss.

## The FAIR Model
Risk = Loss Event Frequency (LEF) × Loss Magnitude (LM).

### Example: RISK-001 (Unauthorized Access to Client Data)
- **Threat Event Frequency (TEF):** 2 times per year (based on external threat intel).
- **Vulnerability (Vuln):** 0.5 (50% chance of success due to existing controls).
- **Loss Event Frequency (LEF):** TEF × Vuln = 1 event per year.
- **Primary Loss (Response & Recovery):** €500,000 (forensics, legal, PR).
- **Secondary Loss (Fines & Reputation):** €1,500,000 (GDPR fine + customer churn).
- **Total Loss Magnitude (LM):** €2,000,000.
- **Annualized Loss Expectancy (ALE):** LEF × LM = €2,000,000 per year.

## Actionable Output
This gives the CISO a defensible number to present to the Board: "Investing €200,000 in stronger IAM controls will reduce our Annualized Loss Expectancy by €1.5M."
