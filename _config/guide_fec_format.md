# FEC (Fichier des Écritures Comptables) – Format Maroc

## Obligation légale
Depuis la loi de finances, les entreprises doivent pouvoir fournir le FEC en cas de contrôle fiscal.
Format imposé par la DGI, à extraire directement du logiciel comptable.

## Structure du fichier (CSV/XML)

| Colonne | Description | Obligatoire |
|---------|-------------|-------------|
| JournalCode | Code du journal (ex: VTE, ACH, BQ, OD, PAIE) | Oui |
| JournalLib | Libellé du journal | Oui |
| EcritureNum | Numéro d'écriture (chronologique) | Oui |
| EcritureDate | Date de l'écriture (JJ/MM/AAAA) | Oui |
| CompteNum | Numéro de compte PCM | Oui |
| CompteLib | Libellé du compte | Oui |
| PieceRef | Référence de la pièce justificative | Oui |
| PieceDate | Date de la pièce | Oui |
| EcritureLib | Libellé de l'écriture | Oui |
| Debit | Montant au débit | Oui (0 si crédit) |
| Credit | Montant au crédit | Oui (0 si débit) |
| Devise | Code devise (MAD par défaut) | Non |
| MontantDevise | Montant en devise | Non |

## Règles de conformité
1. **Numérotation continue**: pas de trous dans les numéros d'écritures
2. **Équilibre**: total débits = total crédits
3. **Non-modifiabilité**: les écritures ne peuvent pas être modifiées après clôture
4. **Séparateur**: point-virgule (;) pour CSV
5. **Encodage**: UTF-8
6. **Exercice**: une extraction par exercice comptable

## Exemple
```
JournalCode;JournalLib;EcritureNum;EcritureDate;CompteNum;CompteLib;PieceRef;PieceDate;EcritureLib;Debit;Credit
VTE;Ventes;1;01/01/2026;4111;Client A;FAC-2026-001;01/01/2026;Vente prestation;12000;0
VTE;Ventes;1;01/01/2026;7311;Prestations;FAC-2026-001;01/01/2026;Vente prestation;0;10000
VTE;Ventes;1;01/01/2026;4511;TVA due;FAC-2026-001;01/01/2026;Vente prestation;0;2000
```

## Test d'extraction
Avant un contrôle fiscal, tester impérativement:
1. L'extraction depuis le logiciel comptable
2. Le format du fichier
3. L'équilibre débits/crédits
4. L'absence de caractères spéciaux problématiques
