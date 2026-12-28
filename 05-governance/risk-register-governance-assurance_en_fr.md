# Risk-register governance assurance / Assurance de gouvernance du registre des risques

## Purpose / Objectif

This control validates the internal consistency and governance completeness of a risk register used in a fictional DORA/NIS2 financial-entity scenario. It reconciles inherent scores, checks residual exposure against inherent exposure, validates ownership, treatment decisions and framework-control references, and classifies residual risk against an explicitly supplied risk-appetite threshold.

Ce contrôle valide la cohérence interne et la complétude de gouvernance d'un registre de risques utilisé dans un scénario fictif d'entité financière DORA/NIS2. Il rapproche les scores de risque inhérent, vérifie que le risque résiduel ne dépasse pas le risque inhérent, valide la responsabilité, les décisions de traitement et les références aux contrôles des référentiels, puis classe le risque résiduel selon un seuil d'appétence explicitement fourni.

## Governance logic / Logique de gouvernance

- Inherent risk is the declared 1-5 likelihood multiplied by the declared 1-5 impact. The stored risk_level must reconcile to this calculation.
- Residual risk must be an integer from zero to the inherent score.
- Every risk requires an accountable owner and a valid treatment: avoid, reduce, transfer or accept.
- Accepted risks require a named authority, rationale, defined scope and ISO-format expiry date. Acceptance must be periodically reviewed.
- Framework mappings must contain explicit, non-empty control references.
- Residual risk above appetite is escalated for a decision; it is not automatically accepted or closed.
- Risk transfer does not remove the organisation's accountability for residual exposure, third-party oversight or continuity.

- Le risque inhérent correspond à la vraisemblance déclarée sur 1 à 5 multipliée par l'impact déclaré sur 1 à 5. Le champ risk_level doit correspondre au calcul.
- Le risque résiduel doit être un entier compris entre zéro et le score inhérent.
- Chaque risque nécessite un responsable et un traitement valide : éviter, réduire, transférer ou accepter.
- Les risques acceptés nécessitent une autorité identifiée, une justification, un périmètre défini et une date d'expiration au format ISO. L'acceptation doit être réexaminée périodiquement.
- Les cartographies doivent contenir des références explicites et non vides aux contrôles.
- Un risque résiduel supérieur à l'appétence est soumis à arbitrage ; il n'est pas automatiquement accepté ou clôturé.
- Le transfert du risque ne supprime pas la responsabilité de l'organisation concernant l'exposition résiduelle, la supervision des tiers ou la continuité.

## Interpretation / Interprétation

The likelihood-impact product is an ordinal prioritisation convention, not a calibrated probability or financial-loss estimate. The appetite threshold is an input to the assessment and must be approved by the organisation's governance authority. Framework references require independent validation against current authoritative texts and the entity's actual applicability. The tool does not determine legal scope or regulatory compliance.

Le produit vraisemblance-impact est une convention de priorisation ordinale, et non une probabilité calibrée ou une estimation de perte financière. Le seuil d'appétence est une entrée de l'évaluation et doit être approuvé par l'autorité de gouvernance de l'organisation. Les références aux référentiels nécessitent une validation indépendante au regard des textes de référence en vigueur et de leur applicabilité réelle à l'entité. L'outil ne détermine ni le périmètre juridique ni la conformité réglementaire.
