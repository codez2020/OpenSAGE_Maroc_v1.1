# MANUEL COMPLET – TRAVAUX DE COMPTABILITÉ POUR CLIENTS AU MAROC

> Conforme CGNC (Code Général de Normalisation Comptable) – Loi 9-88
> Exercice 2026

---

## SOMMAIRE

1. [Processus général](#1-processus-général)
2. [Documents administratifs & contrat](#2-documents-administratifs)
3. [Collecte des pièces comptables](#3-collecte-des-pièces-comptables)
4. [Saisie comptable – quotidien](#4-saisie-comptable)
5. [Déclarations fiscales – mensuel/trimestriel](#5-déclarations-fiscales)
6. [Paie & CNSS](#6-paie)
7. [Rapprochement bancaire](#7-rapprochement-bancaire)
8. [Clôture mensuelle](#8-clôture-mensuelle)
9. [Clôture annuelle – bilan](#9-clôture-annuelle)
10. [Contrôle fiscal – préparation](#10-contrôle-fiscal)
11. [Liste exhaustive des documents](#11-liste-exhaustive)
12. [Modèles de documents (références fichiers)](#12-modèles)

---

## 1. PROCESSUS GÉNÉRAL

### 1.1 Onboarding client
```
1. Entretien – collecte infos société (RC, ICE, Patente, CNSS, IF)
2. Signature lettre de mission / contrat de prestation comptable
3. Ouverture dossier physique + dossier client dans le logiciel
4. Configuration des paramètres: exercice, TVA, plan comptable PCM
5. Collecte historique: balance d'ouverture / situation de départ
6. Mise en place: calendrier des déclarations + échéances
```

### 1.2 Rythme mensuel
```
Semaine 1:  Collecte des pièces du mois précédent
Semaine 2:  Saisie comptable + pointage
Semaine 3:  TVA + IR + CNSS (déclarations)
               Rapprochement bancaire M-1
Semaine 4:  Clôture mensuelle + édition journaux
               Envoi reporting client
```

### 1.3 Rythme annuel
```
Janvier:    Bilan N-1 à finaliser, dépôt liasse fiscale
Février:    Préparation IS, acomptes, DADS
Mars:       IS avant 31/03, CNSS annuelle, IR (déclaration)
Avril:      Dépôt bilan au RC (avant 30/04)
Juin:       Acompte IS 1 (30/06)
Septembre:  Acompte IS 2 (30/09)
Décembre:   Acompte IS 3 (31/12), pré-clôture annuelle
```

---

## 2. DOCUMENTS ADMINISTRATIFS

### 2.1 Contrat de prestation comptable
Doit mentionner:
- Honoraires (forfait mensuel ou basé sur volume)
- Périmètre: saisie, TVA, IS, IR, CNSS, paie, bilan
- Durée, préavis de résiliation
- Responsabilités, confidentialité, archivage

### 2.2 Fiche client / dossier d'adhésion
Infos à collecter:
- Raison sociale, forme juridique (SARL, SA, SNC, AE, etc.)
- Capital social
- ICE, RC, Patente, IF, CNSS
- Adresse du siège social
- Gérant / représentant légal
- Activité principale + activités secondaires
- Régime fiscal (réel normal, réel simplifié, CNS)
- Régime TVA (mensuel, trimestriel)
- Exercice comptable (janv-déc ou dérogatoire)
- Banque(s): nom, agence, RIB
- Effectif

### 2.3 Mandat de déclaration en ligne (obligatoire DGI)
Pour pouvoir déclarer TVA/IS/IR au nom du client via SIMPL.

### 2.4 Checklist annuelle
Classeur client contenant tout l'historique des déclarations, bilans, échanges.

---

## 3. COLLECTE DES PIÈCES COMPTABLES

### Liste des pièces à réclamer au client chaque mois

| Pièce | Provenance | À faire |
|-------|-----------|---------|
| Factures clients émises (ventes) | Client | Vérifier séquence, TVA |
| Factures fournisseurs reçues | Client | Vérifier conformité Art. 146 CGI |
| Relevé bancaire | Banque | Rapprochement |
| État des encaissements | Banque/client | Pointer factures impayées |
| État des décaissements | Banque/client | Pointer factures fournisseurs |
| Notes de crédit / avoirs | Client/fournisseur | Enregistrer |
| Contrats de prêt / leasing | Banque | Échéancier |
| Fiche de paie + charges CNSS | Client | Saisie paie |
| Déclarations TVA / IS / IR | DGI | Vérifier conformité |

### Vérification de conformité des factures (Art. 146 CGI)
Une facture marocaine doit contenir:
- Nom et adresse du fournisseur et du client
- ICE des deux parties
- IF (Identifiant Fiscal)
- Patente / TP (Taxe Professionnelle)
- RC (Registre de Commerce)
- Date d'émission
- Numéro unique séquentiel
- Description des biens/services
- Quantité, prix unitaire HT
- Taux de TVA et montant
- Montant TTC
- Cachet et signature du fournisseur

---

## 4. SAISIE COMPTABLE

### Journal d'achats (code ACH)
```
Fournisseur 4111    Débit
   TVA déductible 4512    Débit
      Banque 5111 / Fournisseur 4111    Crédit
      Compte de charge 61xx/64xx    Crédit
```

### Journal de ventes (code VTE)
```
Client 4211    Débit
   Ventes 71xx/73xx    Crédit
   TVA collectée 4511    Crédit
```

### Journal de banque (code BQ)
```
Banque 5111    Débit (encaissements)
   Clients 4211    Crédit
Banque 5111    Crédit (décaissements)
   Fournisseurs 4111    Débit
```

### Journal de paie (code PAIE)
```
Charges de personnel 6611    Débit
   Personnel 4311    Crédit (salaire net)
   CNSS 4411    Crédit
   AMO 4421    Crédit
   IR retenue 4531    Crédit
CNSS patronale 6621    Débit
   CNSS 4411    Crédit
```

### Journal des OD (OD)
Pour les régularisations, amortissements, provisions, clôture.

---

## 5. DÉCLARATIONS FISCALES

### 5.1 TVA (Taxe sur la Valeur Ajoutée)
| Régime | Périodicité | Date limite |
|--------|-------------|-------------|
| Réel normal | Mensuelle | 18 du mois suivant |
| Réel simplifié | Trimestrielle | 18 du mois suivant le trimestre |

**Calcul:** TVA due = TVA collectée − TVA récupérable

**Taux 2026:** 20%, 14%, 10%, 8%, 0%

**Déduction:**
- TVA sur achats courants: déductible immédiatement
- TVA sur immobilisations: déductible sous conditions
- TVA sur frais de transport: 14%
- TVA sur carburant: non déductible (véhicules tourisme)

### 5.2 IS (Impôt sur les Sociétés)
| Tranche | Taux |
|---------|------|
| Bénéfice < 100 000 MAD | 10% |
| 100 000 – 1 000 000 MAD | 20% |
| > 1 000 000 MAD | 31% |

**Acomptes:** 4 acomptes de 25% (31/03, 30/06, 30/09, 31/12)

**Déclaration annuelle:** avant le 31 mars N+1

**Cotisation minimale:** 0.5% du CA (min 3 000 MAD)

### 5.3 IR / Retenue à la Source
Sur honoraires, commissions, courtages, JDM, locations:
- 30% pour personnes physiques sans établissement stable
- 10% pour honoraires versés à des résidents

### 5.4 CNSS
- Mensuelle: avant le 15 du mois suivant
- Annuelle (DADS): avant le 31 mars
- Taux: 6.74% salarial / 13.09% patronal

---

## 6. PAIE

### Éléments du bulletin de paie
1. Salaire de base
2. Heures supplémentaires (25% / 50%)
3. Primes (ancienneté, rendement, panier, transport)
4. Indemnités (déplacement, logement)
5. Salaire brut

### Retenues
6. CNSS (4.48% plaf. 6 000 MAD)
7. AMO (2.26%)
8. CIMR (optionnel)
9. IR (barème progressif)
10. Avances / acomptes

### Net à payer
11. Salaire net

### Charges patronales
12. CNSS (8.98%)
13. AMO (4.11%)
14. Formation professionnelle (1.6% si applicable)
15. Taxe d'apprentissage (si assujetti)
16. Cotisation accidents du travail (variable)

---

## 7. RAPPROCHEMENT BANCAIRE

À faire chaque mois, pour chaque compte bancaire.

**Processus:**
1. Importer le relevé bancaire
2. Pointer les écritures comptables avec le relevé
3. Identifier les écarts: chèques en circulation, remises en cours
4. Ajuster: frais bancaires, intérêts, agios
5. Lettrage des comptes banque
6. État de rapprochement signé

**Modèle état de rapprochement:**
```
Solde comptable (Banque 5111):               XXXX
+ Chèques en circulation:                    XXX
- Remises en cours d'encaissement:           (XXX)
+/- Autres écarts:                           XXX
= Solde bancaire (relevé):                   XXXX
```

---

## 8. CLÔTURE MENSUELLE

### Checklist mensuelle
- [ ] Toutes les opérations du mois saisies
- [ ] Journaux équilibrés: total débits = total crédits
- [ ] TVA collectée conciliée avec déclaration
- [ ] TVA déductible conciliée
- [ ] Rapprochement bancaire effectué
- [ ] Caisse justifiée (si applicable)
- [ ] Comptes de tiers lettrés (clients, fournisseurs)
- [ ] Balance arrêtée au dernier jour du mois
- [ ] Déclarations déposées dans les délais
- [ ] Archivage des pièces justificatives

### Documents produits
- Balance mensuelle
- Grand livre
- Journaux (achats, ventes, banque, OD)
- État de TVA
- Rapprochement bancaire
- Reporting client (CA, résultat, trésorerie)

---

## 9. CLÔTURE ANNUELLE

### 9.1 Travaux d'inventaire
1. **Inventaire physique** des stocks (quantités + valeurs)
2. **Caisse**: comptage arrêté au 31/12
3. **Banques**: lettrage final, tous les rapprochements
4. **Clients**: relance + provision pour créances douteuses
5. **Fournisseurs**: lettrage, dettes confirmées
6. **Amortissements**: calcul annuités N (prorata)
7. **Provisions**: calcul provisions réglementées et pour risques
8. **Charges à payer**: factures non parvenues au 31/12
9. **Produits à recevoir**: factures à établir au 31/12
10. **Charges constatées d'avance**: abonnements, assurances
11. **Produits constatés d'avance**: loyers perçus d'avance
12. **Écart de conversion**: devises

### 9.2 Écritures de régularisation
- Amortissements: 6191 → 28xx
- Provisions: 6192 → 39xx/49xx/59xx
- Charges à payer: 6xxx → 44xx/45xx
- Produits à recevoir: 27xx/44xx → 7xxx
- Charges constatées d'avance: 4811 → 6xxx
- Produits constatés d'avance: 7xxx → 4821

### 9.3 États financiers CGNC
1. **Bilan** (Actif / Passif)
2. **CPC** (Compte de Produits et Charges)
3. **ESG** (État des Soldes de Gestion)
4. **ETIC** (État des Informations Complémentaires – tableau des immobilisations, amortissements, provisions, créances, dettes, etc.)
5. **Tableau de trésorerie** (si requis)

### 9.4 Affectation du résultat
```
Résultat net = Bénéfice ou Perte
Affectation du résultat:
  - Réserve légale (5% jusqu'à 10% du capital)
  - Réserve statutaire (si prévue)
  - Report à nouveau
  - Dividendes (si décision AG)
```

### 9.5 Dépôt légal
- Liasse fiscale (bilan + CPC + ETIC + annexes) → DGI
- Dépôt au greffe du tribunal de commerce: avant 30 avril
- Publications légales (si SA)

---

## 10. CONTRÔLE FISCAL – PRÉPARATION

### Documents à avoir en permanence (checklist 20 points)
Voir le fichier `_config\guide_controle_fiscal.md` pour le détail.

### Points critiques de contrôle DGI:
1. **Continuité de numérotation** des factures et journaux
2. **Conformité des factures** (Art. 146 CGI) – mentions obligatoires
3. **TVA déductible** – bien justifiée, ne pas déduire la TVA sur carburant
4. **Amortissements** – durées d'usage, prorata première année
5. **Charges non déductibles** – amendes, pénalités, cadeaux d'affaires
6. **Rémunérations** – IR retenue à la source bien déclarée
7. **Comptes courants d'associés** – rémunération, rachat
8. **Provisions** – justifiées, non réintégrées

---

## 11. LISTE EXHAUSTIVE DES DOCUMENTS

### Documents administratifs & contractuels
| # | Document | Fichier |
|---|----------|---------|
| 1 | Contrat de prestation comptable | `TEMPLATES\contrats\contrat_prestation_comptable.html` |
| 2 | Lettre de mission | `TEMPLATES\contrats\lettre_mission.html` |
| 3 | Fiche client / dossier d'adhésion | `CLIENTS\_NOUVEAU_CLIENT\01_ADMIN\fiche_client.md` |
| 4 | Mandat de déclaration DGI | `CLIENTS\_NOUVEAU_CLIENT\01_ADMIN\mandat_dgi.md` |
| 5 | Convention de confidentialité | `TEMPLATES\contrats\confidentialite.html` |

### Documents commerciaux quotidiens
| # | Document | Fichier |
|---|----------|---------|
| 6 | Facture/Factura | `TEMPLATES\factures\facture_template.html` |
| 7 | Devis | `TEMPLATES\devis\devis_template.html` |
| 8 | Bon de livraison | `TEMPLATES\bons_livraison\bon_livraison_template.html` |
| 9 | Note de crédit / Avoir | `TEMPLATES\factures\note_credit.html` |
| 10 | Facture proforma | `TEMPLATES\factures\proforma.html` |
| 11 | Reçu / Quittance | `TEMPLATES\factures\recu.html` |
| 12 | Lettre de relance (3 niveaux) | `TEMPLATES\lettres_relance\` |

### Documents comptables internes
| # | Document | Fichier |
|---|----------|---------|
| 13 | Journal d'achats | `EXERCICES_FISCAUX\2026\` |
| 14 | Journal de ventes | Généré par logiciel |
| 15 | Journal de banque | Généré par logiciel |
| 16 | Journal de paie | Généré par logiciel |
| 17 | Journal des OD | Généré par logiciel |
| 18 | Grand livre | Généré par logiciel |
| 19 | Balance | Généré par logiciel |
| 20 | FEC | Export logiciel |

### Documents fiscaux
| # | Document | Fichier |
|---|----------|---------|
| 21 | Déclaration TVA mensuelle | `TEMPLATES\declarations_tva\declaration_tva_template.xlsx.md` |
| 22 | Relevé TVA collectée | À générer |
| 23 | Relevé TVA déductible | À générer |
| 24 | Déclaration IS + acomptes | `TOOLS\scripts_python\morocco_is_calculator.py` |
| 25 | Déclaration IR (professionnel) | `EXERCICES_FISCAUX\2026\03_IR\` |
| 26 | IR retenue à la source | `EXERCICES_FISCAUX\2026\03_IR\retenue_source\` |
| 27 | Déclaration CNSS mensuelle | `EXERCICES_FISCAUX\2026\04_CNSS\mensuel\` |
| 28 | DADS (CNSS annuelle) | `EXERCICES_FISCAUX\2026\04_CNSS\annuel\` |

### Documents de paie
| # | Document | Fichier |
|---|----------|---------|
| 29 | Bulletin de paie | `TEMPLATES\paie\bulletin_paie.html` |
| 30 | État des salaires | `TEMPLATES\paie\etat_salaires.md` |
| 31 | Registre du personnel | `CLIENTS\_NOUVEAU_CLIENT\07_PAIE\registre_personnel.md` |
| 32 | Attestation de travail | `TEMPLATES\paie\attestation_travail.html` |

### Documents bancaires
| # | Document | Fichier |
|---|----------|---------|
| 33 | État de rapprochement bancaire | `TEMPLATES\bank\rapprochement_bancaire.md` |
| 34 | Relevé bancaire (réception) | `CLIENTS\_NOUVEAU_CLIENT\04_BANQUE\releves\` |

### Documents de clôture annuelle
| # | Document | Fichier |
|---|----------|---------|
| 35 | Plan d'amortissement | `_config\taux\calcul_amortissement.md` |
| 36 | État des provisions | `EXERCICES_FISCAUX\2026\05_BILANS\etat_provisions.md` |
| 37 | Inventaire physique stocks | `EXERCICES_FISCAUX\2026\05_BILANS\inventaire_stocks.md` |
| 38 | Bilan (Actif/Passif) | `EXERCICES_FISCAUX\2026\05_BILANS\bilan_template.html` |
| 39 | CPC | `EXERCICES_FISCAUX\2026\06_CPC\cpc_template.html` |
| 40 | ESG | `_config\guide_esg.md` |
| 41 | ETIC | `EXERCICES_FISCAUX\2026\05_BILANS\etic_template.md` |
| 42 | Liasse fiscale complète | `EXERCICES_FISCAUX\2026\05_BILANS\liasse_fiscale.md` |
| 43 | Rapport de gestion | `EXERCICES_FISCAUX\2026\05_BILANS\rapport_gestion.md` |
| 44 | PV d'assemblée générale (affectation résultat) | `TEMPLATES\contrats\pv_ag.html` |
| 45 | Tableau de variation des capitaux propres | `EXERCICES_FISCAUX\2026\05_BILANS\capitaux_propres.md` |

### Documents de gestion & reporting
| # | Document | Fichier |
|---|----------|---------|
| 46 | Tableau de bord KPI | `_config\tableau_de_bord_kpi.md` |
| 47 | Reporting mensuel client | `TEMPLATES\reporting\reporting_mensuel.md` |
| 48 | Budget prévisionnel | `TEMPLATES\reporting\budget_previsionnel.md` |
| 49 | Suivi trésorerie | `TEMPLATES\reporting\suivi_tresorerie.md` |

### Archives légales
| Document | Durée de conservation |
|----------|----------------------|
| Livres comptables (journaux, grand livre) | 10 ans |
| Pièces justificatives (factures, contrats) | 10 ans |
| Déclarations fiscales | 10 ans |
| Bulletins de paie | 5 ans |
| Registre du personnel | 5 ans après départ |
| États financiers | 10 ans |
| Procès-verbaux d'AG | 10 ans |
| FEC | 10 ans |

---

## 12. MODÈLES – RÉFÉRENCES FICHIERS

Tous les modèles et templates sont organisés dans le dossier `BOOKKEEPING\MODELLES\`:

```
BOOKKEEPING/
├── MODELLES/
│   ├── ADMIN/          ← Contrats, lettres de mission, fiches clients
│   ├── COMMERCIAL/     ← Factures, devis, BL, avoirs, reçus
│   ├── FISCAL/         ← TVA, IS, IR, CNSS
│   ├── PAIE/           ← Bulletins, DADS, attestations
│   ├── BANQUE/         ← Rapprochements
│   ├── CLOTURE/        ← Bilan, CPC, ESG, ETIC, inventaire
│   └── REPORTING/      ← KPI, budgets, trésorerie
├── CLIENTS/
│   └── [CLIENT]/
│       ├── 01_ADMIN/
│       ├── 02_FACTURES_EMISES/
│       ├── 03_FACTURES_RECUES/
│       ├── 04_BANQUE/
│       ├── 05_FISCAL/
│       ├── 06_CNSS/
│       ├── 07_PAIE/
│       └── 08_RAPPORTS/
└── EXERCICES_FISCAUX/
    └── 2026/
        ├── 01_TVA/[mois]/
        ├── 02_IS/
        ├── 03_IR/
        ├── 04_CNSS/
        ├── 05_BILANS/
        ├── 06_CPC/
        └── 07_LIAISON_BANCAIRE/
```

---

> Ce manuel est un guide pratique. Chaque dossier client est unique – adaptez la méthodologie à la taille, au secteur et au régime fiscal de chaque client.
