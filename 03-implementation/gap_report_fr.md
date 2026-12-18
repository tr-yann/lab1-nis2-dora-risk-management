# Rapport automatisé des écarts de conformité

**4 constats détectés dans le jeu de données de démonstration fourni.**

## Constats détaillés et correspondance avec les risques

### Ressource : `client_data_bucket`
**Problème :** Bucket S3 accessible publiquement (risque de fuite de données ; ACL configurée sur `public-read`).
- **ISO 27001 :** A.8.12, A.8.24
- **NIST CSF 2.0 :** PR.DS-05, PR.PS-01
- **DORA :** article 9 (protection et prévention)
- **NIS2 :** lorsque DORA s'applique en tant qu'acte sectoriel spécifique, ne pas cumuler les mêmes exigences de gestion des risques TIC. Toute applicabilité résiduelle de NIS2 doit être évaluée séparément selon l'entité et la transposition française.

**Risques associés au registre :** RISK-002, RISK-004, RISK-011, RISK-012, RISK-027, RISK-028.

### Ressource : `client_data_bucket`
**Problème :** Absence de chiffrement côté serveur (aucun bloc de configuration de chiffrement détecté).
- **ISO 27001 :** A.8.24
- **NIST CSF 2.0 :** PR.DS-02
- **DORA :** article 9
- **NIS2 :** l'article 21, paragraphe 2, point h), concerne la cryptographie et le chiffrement ; son applicabilité résiduelle doit être vérifiée sans dupliquer les exigences sectorielles de DORA.

**Risques associés au registre :** RISK-004, RISK-011, RISK-027, RISK-028.

### Ressource : `backup_bucket`
**Problème :** Absence de chiffrement côté serveur (aucun bloc de configuration de chiffrement détecté).
- **ISO 27001 :** A.8.24
- **NIST CSF 2.0 :** PR.DS-02
- **DORA :** article 9
- **NIS2 :** toute applicabilité résiduelle de l'article 21, paragraphe 2, point h), doit être évaluée séparément.

**Risques associés au registre :** RISK-004, RISK-011, RISK-027, RISK-028.

### Ressource : `GLOBAL`
**Problème :** Journalisation CloudTrail désactivée (aucune ressource `aws_cloudtrail` n'est présente dans l'environnement).
- **ISO 27001 :** A.8.15, A.8.16
- **NIST CSF 2.0 :** DE.CM-01, DE.AE-02
- **DORA :** articles 9 et 10 (protection, prévention et détection)
- **NIS2 :** l'article 21, paragraphe 2, point b), concerne le traitement des incidents et non la journalisation. Ne pas le citer comme référence directe pour un contrôle de journalisation ; évaluer séparément les obligations NIS2 résiduelles.

**Risques associés au registre :** RISK-001, RISK-002, RISK-010, RISK-012.

## Limites d'interprétation

Ce rapport reflète uniquement les contrôles exécutés sur l'état Terraform de démonstration fourni. Il ne constitue ni une évaluation exhaustive de conformité, ni un avis juridique, ni une certification. Les correspondances réglementaires et les risques associés doivent être validés au regard du périmètre réel, des preuves disponibles, de la classification de l'entité et du contexte organisationnel avant toute décision. Les constats sont des résultats d'exemple et ne démontrent pas qu'un compte AWS réel a été évalué.
