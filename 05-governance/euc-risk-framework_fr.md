[🇬🇧 Read in English](euc-risk-framework_en.md) | 🇫🇷 Version Française

# Cadre de Gouvernance des EUC (End User Computing)

## 1. Qu'est-ce qu'un EUC ?
L'End User Computing (EUC) désigne les applications et outils développés par les utilisateurs métier en dehors du département IT. Exemples :
- Tableaux Excel avec des macros VBA complexes (utilisés pour la modélisation financière).
- Bases de données Microsoft Access.
- Applications low-code (Power Apps, Power Automate).
- Scripts (Python, PowerShell) utilisés pour le traitement des données.

## 2. Le Risque
En vertu de DORA, les institutions financières doivent gouverner tous les risques TIC, y compris le Shadow IT. Une macro Excel non gérée peut contenir une erreur logique provoquant une perte financière massive, ou une faille de sécurité divulguant des données sensibles.

## 3. Le Cycle de Vie de la Gouvernance EUC

### Étape 1 : Inventaire et Découverte
- **Action :** Mener un recensement de tous les outils EUC. Ne pas se fier à l'IT ; interroger directement les unités métier.
- **Livrable :** Un registre d'inventaire contenant le nom de l'outil, le propriétaire, le département et la criticité métier.

### Étape 2 : Classification (Niveaux de Risque)
Tous les fichiers Excel ne sont pas égaux. Nous les classons en fonction de l'impact :
- **Niveau 1 (Critique) :** Impacte directement le reporting financier, la conformité réglementaire ou les fonds clients. Nécessite des contrôles IT stricts.
- **Niveau 2 (Important) :** Soutient la prise de décision interne. Nécessite une revue périodique.
- **Niveau 3 (Faible) :** Gestion locale de l'équipe. La protection standard des données s'applique.

### Étape 3 : Contrôles et Remédiation
Pour les EUC de Niveau 1, les contrôles suivants sont obligatoires :
- **Contrôle d'Accès :** Le fichier doit être stocké sur un serveur sécurisé et gouverné (SharePoint/OneDrive), pas sur un bureau local.
- **Contrôle de Version :** Fini les "Budget_v3_FINAL_v2.xlsx". Un système de versioning formel est requis.
- **Intégrité des Données :** La logique de la macro doit être revue par un second développeur.
- **Continuité d'Activité :** Une procédure de contournement manuelle documentée si la macro échoue.

### Étape 4 : Reporting KPI/KRI
- **KPI :** Pourcentage des EUC de Niveau 1 qui ont été inventoriés.
- **KRI :** Nombre d'EUC de Niveau 1 sans vérification logique revue par les pairs.
