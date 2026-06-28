# Facture Électronique Maroc – Guide 2026

## Contexte
La DGI (Direction Générale des Impôts) rend la facture électronique obligatoire progressivement à partir de 2026, conformément à l'article 145-IX du CGI.

## Formats acceptés
- **UBL 2.1** (Universal Business Language) — Format privilégié par la plateforme DGI
- **CII** (Cross-Industry Invoice, UN/CEFACT)
- Les PDF signés ne suffisent PAS — le document doit être en XML structuré

## Mentions obligatoires
| Champ | Description |
|-------|-------------|
| IF émetteur | Identifiant Fiscal |
| ICE émetteur | Identifiant Commun de l'Entreprise |
| TP | Taxe Professionnelle |
| IF client | Identifiant Fiscal du client |
| ICE client | ICE du client |
| Date d'émission | Format JJ/MM/AAAA |
| Numéro séquentiel | Unique, continue, pas de trous |
| Description | Nature précise des biens/services |
| Montant HT | Hors taxes |
| Taux TVA | Taux applicable |
| Montant TVA | Calculé |
| Montant TTC | Toutes taxes comprises |
| Signature électronique qualifiée | Via un PSCO agréé par l'ANRT |

## Plateforme nationale
- **fatourati.gov.ma** — portail gratuit pour TPE/indépendants (annoncé)
- API REST / EDI pour intégration ERP
- Opérateurs de dématérialisation accrédités

## Calendrier prévisionnel
| Phase | Assujettis | Échéance |
|-------|-----------|----------|
| 1 | Grandes entreprises (CA > 50M MAD) | 2026 |
| 2 | PME (CA > 10M MAD) | 2027 |
| 3 | Toutes les entreprises | 2028 |

## Préparation
1. Mettre à jour le logiciel de facturation (compatibilité UBL 2.1)
2. Obtenir un certificat de signature électronique (ANRT)
3. Former les équipes comptables
4. Tester l'API avec la plateforme DGI
5. Archiver: 10 ans minimum (avec chaîne d'intégrité SHA-256)

## Sanctions
- Absence de facture électronique: amende de 100% du montant
- Non-conformité technique: 5% du montant par mois de retard

## Ressources
- Portail DGI: https://www.tax.gov.ma
- ANRT (certificats): https://www.anrt.ma
- Plateforme facturation: https://fatourati.gov.ma
