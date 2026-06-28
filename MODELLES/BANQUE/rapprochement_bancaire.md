# ÉTAT DE RAPPROCHEMENT BANCAIRE

Mois: [MOIS] [ANNEE]
Compte: Banque [NOM_BANQUE] — Compte n° [COMPTE]
Date d'arrêté: [DATE]

## 1. Solde comptable (livre banque)

| Libellé | Montant |
|---------|---------|
| Solde Banque 5111 au [DATE] | [SOLDE_COMPTABLE] |

## 2. Solde bancaire (relevé)

| Libellé | Montant |
|---------|---------|
| Solde relevé bancaire au [DATE] | [SOLDE_BANCAIRE] |

## 3. Écart à expliquer

### Éléments figurant dans la comptabilité mais pas dans le relevé:

| Date | Libellé | Montant |
|------|---------|---------|
| | Chèques en circulation (non débités) | |
| | - Chèque n° [NUM] du [DATE] | [MONTANT] |
| | - Chèque n° [NUM] du [DATE] | [MONTANT] |
| | Total chèques en circulation | [TOTAL] |
| | Remises en cours d'encaissement (non créditées) | |
| | - Remise n° [NUM] du [DATE] | [MONTANT] |
| | Total remises en cours | [TOTAL] |

### Éléments figurant sur le relevé mais pas dans la comptabilité:

| Date | Libellé | Montant |
|------|---------|---------|
| | Agios bancaires | [AGIOS] |
| | Frais de tenue de compte | [FRAIS] |
| | Intérêts créditeurs | [INTERETS] |
| | Virements non comptabilisés | [VIREMENTS] |
| | Autres | [AUTRES] |

## 4. Rapprochement final

| Étape | Montant |
|-------|---------|
| Solde comptable (5111) | A |
| + Frais/agios à comptabiliser | B |
| - Intérêts à comptabiliser | (C) |
| + Chèques en circulation | D |
| - Remises en cours | (E) |
| = **Solde rapproché = Solde bancaire** | **F** |

## 5. Écritures de régularisation à passer

```
[Date]  6147  Services bancaires       [AGIOS]
        6311  Intérêts                    [INTERETS]
            5111  Banque                         [TOTAL]
```

**Visa comptable:** _______________  **Date:** _______________
