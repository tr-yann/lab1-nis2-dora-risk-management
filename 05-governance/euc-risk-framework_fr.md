[Read in English](euc-risk-framework_en.md) | Version Française

# Cadre de gouvernance des EUC (End User Computing)

## 1. Qu'est-ce qu'un EUC ?
L'End User Computing (EUC) désigne les applications et outils développés ou configurés par les utilisateurs métier en dehors des processus formels de réalisation informatique. Exemples :
- Tableaux Excel avec des macros VBA complexes utilisées pour la modélisation financière.
- Bases de données Microsoft Access.
- Applications low-code telles que Power Apps et Power Automate.
- Scripts Python ou PowerShell utilisés pour le traitement de données métier.

## 2. Risques et contexte réglementaire
Les outils EUC peuvent créer des risques opérationnels, de sécurité, de protection des données et de reporting lorsqu'ils ne sont ni inventoriés, ni attribués à un responsable, ni testés, ni maintenus. Pour les entités financières relevant du champ d'application de DORA, les outils EUC qui soutiennent des services TIC ou des fonctions critiques ou importantes doivent être pris en compte dans les dispositifs de gestion des actifs et des risques TIC de l'entité. DORA ne prescrit pas un ensemble universel de contrôles EUC ; ce cadre ne signifie donc pas que chaque tableur ou script métier est individuellement soumis à une exigence DORA spécifique.

## 3. Cycle de gouvernance des EUC fondé sur les risques

### Étape 1 : Inventaire et découverte
- **Action :** Identifier les outils EUC en sollicitant les unités métier et en complétant les inventaires informatiques. Ne pas s'appuyer uniquement sur les inventaires de l'IT.
- **Livrable :** Un inventaire comprenant le nom de l'outil, son responsable redevable, le domaine métier, la finalité, les données traitées, les dépendances et la criticité évaluée.

### Étape 2 : Classification
Classer les outils EUC selon leur impact métier, la sensibilité des données, leur complexité, la fréquence des changements et leur dépendance aux processus critiques. Les niveaux suivants constituent un modèle illustratif et non une classification réglementaire :
- **Niveau 1 (Critique) :** Soutient directement le reporting financier, des obligations réglementaires, les fonds des clients ou un processus métier critique. Appliquer une gouvernance renforcée et des vérifications indépendantes.
- **Niveau 2 (Important) :** Soutient des décisions internes significatives ou des processus opérationnels. Appliquer des règles documentées de responsabilité, de gestion des changements et de revue périodique.
- **Niveau 3 (Faible) :** Soutient des activités locales à impact limité. Appliquer des mesures proportionnées de sécurité et de protection des données.

### Étape 3 : Contrôles fondés sur les risques
Pour les outils EUC présentant un risque élevé, envisager les contrôles suivants en fonction du risque évalué :
- **Contrôle d'accès :** Stocker les fichiers critiques pour l'activité dans un espace approuvé, à accès contrôlé et sauvegardé, plutôt que sur des équipements locaux non gérés.
- **Gestion des versions :** Conserver l'historique des versions et une piste d'approbation identifiable pour les changements significatifs.
- **Intégrité des données :** Faire vérifier de manière indépendante les formules, macros et scripts importants, avec des tests proportionnés à leur impact.
- **Continuité d'activité :** Documenter une procédure manuelle de contournement ou de reprise lorsque l'interruption pourrait affecter un processus important.
- **Gestion des changements et responsabilité :** Désigner un responsable métier redevable et définir les modalités de revue, d'approbation des changements et de retrait.

### Étape 4 : Reporting KPI/KRI
- **KPI :** Pourcentage des outils EUC à risque élevé inventoriés et attribués à un responsable redevable.
- **KRI :** Nombre d'outils EUC à risque élevé utilisés sans revue documentée, dispositif de reprise testé ou contrôle d'accès approprié.

*Les niveaux, contrôles et indicateurs ci-dessus constituent un modèle pratique de gouvernance. Ils doivent être adaptés à l'appétence au risque, aux obligations applicables et au contexte opérationnel de l'organisation.*
