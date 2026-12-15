# Rapport automatisé des écarts de conformité

<badge>Document de démonstration</badge>

**4 constats détectés dans le jeu de données de démonstration.**

## Constats détaillés et correspondance avec les risques

### Ressource : `client_data_bucket`

**Problème :** Bucket S3 accessible publiquement (risque de fuite de données ; ACL configurée sur `public-read`).

- **ISO 27001 :** A.8.12, A.8.24
- **NIST CSF 2.0 :** PR.DS-05, PR.PS-01
- **NIS2, article 21 :** 21(2)(h)
- **DORA :** article 9

**Risques associés au registre :**
- RISK-002 : utilisation abusive des accès privilégiés par un administrateur interne.
- RISK-004 : mauvaise configuration cloud exposant un stockage S3 public.
- RISK-011 : violation de données personnelles liée au transfert non chiffré de données clients.
- RISK-012 : exfiltration de données par un initié (portefeuilles financiers des clients).
- RISK-027 : utilisation d'algorithmes cryptographiques obsolètes.
- RISK-028 : gestion inadéquate des clés (secrets codés en dur).

---

### Ressource : `client_data_bucket`

**Problème :** Absence de chiffrement côté serveur (risque cryptographique ; aucun bloc de configuration de chiffrement détecté).

- **ISO 27001 :** A.8.24
- **NIST CSF 2.0 :** PR.DS-02
- **NIS2, article 21 :** 21(2)(h)
- **DORA :** article 9

**Risques associés au registre :**
- RISK-004 : mauvaise configuration cloud exposant un stockage S3 public.
- RISK-011 : violation de données personnelles liée au transfert non chiffré de données clients.
- RISK-027 : utilisation d'algorithmes cryptographiques obsolètes.
- RISK-028 : gestion inadéquate des clés (secrets codés en dur).

---

### Ressource : `backup_bucket`

**Problème :** Absence de chiffrement côté serveur (risque cryptographique ; aucun bloc de configuration de chiffrement détecté).

- **ISO 27001 :** A.8.24
- **NIST CSF 2.0 :** PR.DS-02
- **NIS2, article 21 :** 21(2)(h)
- **DORA :** article 9

**Risques associés au registre :**
- RISK-004 : mauvaise configuration cloud exposant un stockage S3 public.
- RISK-011 : violation de données personnelles liée au transfert non chiffré de données clients.
- RISK-027 : utilisation d'algorithmes cryptographiques obsolètes.
- RISK-028 : gestion inadéquate des clés (secrets codés en dur).

---

### Ressource : `GLOBAL`

**Problème :** Journalisation CloudTrail désactivée (risque de détection ; aucune ressource `aws_cloudtrail` présente dans l'environnement).

- **ISO 27001 :** A.8.15, A.8.16
- **NIST CSF 2.0 :** DE.CM-01, DE.AE-02
- **NIS2, article 21 :** 21(2)(b)
- **DORA :** article 10

**Risques associés au registre :**
- RISK-001 : accès non autorisé aux données d'investissement des clients.
- RISK-002 : utilisation abusive des accès privilégiés par un administrateur interne.
- RISK-010 : lacunes de journalisation empêchant la détection des incidents.
- RISK-012 : exfiltration de données par un initié (portefeuilles financiers des clients).

---

## Limites d'interprétation

Ce rapport reflète uniquement les contrôles exécutés sur l'état Terraform de démonstration fourni. Il ne constitue ni une évaluation exhaustive de conformité, ni un avis juridique, ni une certification. Les correspondances réglementaires et les risques associés doivent être validés au regard du périmètre réel, des preuves disponibles et du contexte de l'organisation avant toute décision.