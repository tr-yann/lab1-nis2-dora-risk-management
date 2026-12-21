[Read in English](risk-methodology_en.md) | Version Française

# Méthodologie d'Évaluation des Risques

## Choix du Cadre : EBIOS RM comme implémentation de l'ISO 27005

EBIOS RM (ANSSI) est la méthode nationale française de gestion des risques. L'ISO 27005:2022 fournit un modèle pour la gestion des risques mais ne prescrit pas de méthode spécifique. EBIOS RM est une instanciation valide de l'ISO 27005, largement reconnue en France et de plus en plus en Europe.

**Décision :** Utiliser EBIOS RM comme méthode principale (contexte réglementaire français, reconnaissance par l'ANSSI), avec l'ISO 27005 comme cadre conceptuel pour la terminologie et le modèle de risque. Cette approche fournit une méthode structurée et une relation traçable avec l'ISO 27005. Son adéquation aux attentes de supervision doit toutefois être vérifiée pour l'entité, ses activités et les exigences applicables ; son utilisation ne garantit pas à elle seule la conformité.

**Alternatives rejetées :**
- ISO 27005 pure : trop abstraite, pas de structure d'atelier concrète.
- OCTAVE : moins reconnue dans le secteur financier français.
- CRAMM : héritage, adoption en déclin.

## Les Cinq Ateliers EBIOS RM (adaptés)

### Atelier 1 : Cadrage et Socle
- Définir le périmètre : plateforme de services d'investissement, données clients, fournisseurs TIC.
- Socle de sécurité : ISO 27001 Annexe A + NIS2 Art. 21 + DORA Ch. II.
- Résultat : document de périmètre, inventaire des actifs, ensemble de contrôles de base.

### Atelier 2 : Sources de Risque et Objectifs
- **Sources de risque intentionnelles** (focus EBIOS RM) : cybercriminels, États-nations, initiés, hacktivistes.
- **Sources de risque non intentionnelles** (exigence ISO 27005, ajoutées) : erreur humaine, défaillance technique, catastrophe naturelle.
- Résultat : registre des sources de risque, évaluation de la valeur métier.

### Atelier 3 : Scénarios Stratégiques
- Mapper les sources de risque aux objectifs métier.
- Résultat : scénarios de risque stratégiques (ex: "un acteur étatique cible les données clients pour causer un dommage réputationnel").

### Atelier 4 : Scénarios Opérationnels
- Mapper les scénarios stratégiques aux chemins d'attaque techniques (MITRE ATT&CK).
- Résultat : scénarios opérationnels avec probabilité/impact.

### Atelier 5 : Traitement du Risque
- Options de traitement : éviter, réduire, transférer, accepter.
- Mapper aux contrôles de l'Annexe A de l'ISO 27001.
- Résultat : registre des risques avec plans de traitement, brouillon de SoA.

## Cotation des Risques

**Probabilité** (1-4) : basée sur la capacité de la menace, l'exposition, les contrôles existants.
**Impact** (1-4) : basé sur les conséquences NIS2/DORA/RGPD (réglementaire, financier, réputationnel, opérationnel).
**Niveau de risque** = Probabilité × Impact (1-16)

- 1-4 : Faible (accepter)
- 5-8 : Moyen (surveiller, traiter si rentable)
- 9-12 : Élevé (traitement requis)
- 13-16 : Critique (traitement immédiat, escalade au conseil)

## Approche de Cartographie des Contrôles

Chaque risque est mappé à :
1. **ISO 27001:2022 Annexe A** (primaire)
2. **ISO 27002:2022** (comment implémenter)
3. **NIST CSF 2.0** (Gouverner/Identifier/Protéger/Détecter/Répondre/Récupérer)
4. **NIS2 Article 21** (si applicable)
5. **DORA** (si applicable)

## 5. Alignement PSSIE (Exigences de l'État Français)
Pour les organisations travaillant avec le secteur public français (ou les entités critiques), la méthodologie des risques doit également s'aligner sur la **PSSIE** (Politique de Sécurité des Systèmes d'Information de l'État).

Alors que l'ISO 27005 et EBIOS RM se concentrent sur le risque de l'organisation, la PSSIE se concentre sur la protection des informations de l'État et la continuité des services publics.
- **Mapping :** Chaque risque lié aux services publics (ex: hébergement de données citoyennes) doit être mappé aux zones de sécurité de la PSSIE (ex: "Zone de confiance", "Zone démilitarisée").
- **Homologation :** Le plan de traitement des risques doit alimenter le processus d'**Homologation de Sécurité (HAS)**, qui est obligatoire pour les systèmes d'information de l'État. Notre registre des risques sert de contribution principale au dossier HAS.

## Note sur l'applicabilité et l'interprétation

EBIOS RM est une méthode structurée d'évaluation des risques qui peut être utilisée en cohérence avec les principes de l'ISO 27005 ; son utilisation ne signifie pas automatiquement que toutes les attentes des autorités de supervision sont satisfaites. Les niveaux de cotation de ce document constituent un modèle interne illustratif, et non une échelle définie par l'ISO, NIS2 ou DORA. La PSSIE concerne les systèmes d'information de l'État français et les dispositifs relevant de son champ ; elle n'est pas automatiquement obligatoire pour toute organisation privée ou toute entité critique. Confirmer son applicabilité et toute exigence d'homologation auprès de l'autorité compétente et dans le cadre contractuel applicable.
