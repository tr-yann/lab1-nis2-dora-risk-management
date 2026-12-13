[🇬🇧 Read in English](fair-methodology_en.md) | 🇫🇷 Version Française

# Analyse Quantitative des Risques (Méthode FAIR)

## Pourquoi le Risque Qualitatif ne Suffit Plus
Le registre de ce lab utilise une notation qualitative (ex: Probabilité 3 x Impact 4 = 12). Cependant, les membres du Conseil et les DAF ont besoin de connaître l'impact financier. Nous utilisons le modèle **FAIR (Factor Analysis of Information Risk)** pour traduire les risques techniques en pertes financières.

## Le Modèle FAIR
Risque = Fréquence des Événements de Perte (LEF) × Magnitude de la Perte (LM).

### Exemple : RISK-001 (Accès Non Autorisé aux Données Clients)
- **Fréquence des Événements de Menace (TEF) :** 2 fois par an (basé sur le renseignement externe).
- **Vulnérabilité (Vuln) :** 0,5 (50 % de chances de succès en raison des contrôles existants).
- **Fréquence des Événements de Perte (LEF) :** TEF × Vuln = 1 événement par an.
- **Perte Primaire (Réponse & Rétablissement) :** 500 000 € (forensique, juridique, RP).
- **Perte Secondaire (Amendes & Réputation) :** 1 500 000 € (amende RGPD + perte de clients).
- **Magnitude Totale de la Perte (LM) :** 2 000 000 €.
- **Perte Annuelle Attendue (ALE) :** LEF × LM = 2 000 000 € par an.

## Livrable Actionnable
Cela donne au CISO un chiffre défendable à présenter au Conseil : "Investir 200 000 € dans des contrôles IAM plus forts réduira notre Perte Annuelle Attendue de 1,5 M€."
