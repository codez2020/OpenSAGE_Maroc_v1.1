# Tableau d'Amortissement – Maroc (CGNC)

## Modes d'amortissement autorisés (CGNC)
- **Linéaire**: obligation légale pour la comptabilité sociale
- **Dégressif**: possible pour certains biens (avantage fiscal)
- **Accéléré**: cas spécifiques (immobilisations liées à la pollution, etc.)

## Durées d'usage standards

| Catégorie | Durée | Taux linéaire |
|-----------|-------|---------------|
| Constructions | 20 ans | 5% |
| Installations techniques | 10 ans | 10% |
| Matériel et outillage | 10 ans | 10% |
| Matériel de transport (véhicules) | 5 ans | 20% |
| Mobilier de bureau | 10 ans | 10% |
| Matériel informatique | 3-5 ans | 20-33% |
| Logiciels | 1-3 ans | 33-100% |
| Agencements et installations | 10 ans | 10% |
| Matériel de bureau | 5-10 ans | 10-20% |

## Tableau d'amortissement linéaire

```
Bien: [NOM_BIEN]  |  Valeur d'origine: [VO] MAD
Date d'acquisition: [DATE] | Durée: [N] ans | Taux: [T]%

| Année | VNC début | Annuité | Amort. cumulés | VNC fin |
|-------|-----------|---------|----------------|---------|
| 2026  | [VO]      | [VO*T]  | [CUML]         | [VNC]   |
| 2027  | ...       | ...     | ...            | ...     |
| ...   | ...       | ...     | ...            | ...     |
```

### Formules
- **Annuité** = VO × Taux (pleine année)
- **Première année (prorata)**: Annuité = VO × Taux × (Jours restants / 360)
- **VNC (Valeur Nette Comptable)** = VO − Amortissements cumulés

## Comptabilisation
- Débit: **6191** (Dotations aux amortissements) — Charge
- Crédit: **2832** (Amortissements) — Compte d'actif soustracteur

## Règles spécifiques Maroc
- Méthode linéaire obligatoire sauf option pour le dégressif
- Amortissement fiscal minimum obligatoire (CGI)
- Les véhicules de tourisme: plafond d'amortissement fiscal (300K MAD TTC)
- Amortissement des frais d'établissement: 5 ans maximum
- Reprise des amortissements en cas de cession d'immobilisation
