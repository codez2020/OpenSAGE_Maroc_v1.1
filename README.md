# BOOKKEEPING MAROC – Environnement de Comptabilité

## Structure
```
BOOKKEEPING/
├── _config/                     ← Taux, PCM, guides (fiscal, paie, FEC, KPI, ESG)
│   ├── manuel_comptabilite_maroc.md ← ★ MÉTHODOLOGIE COMPLÈTE (SOP 50 pages)
│   ├── taux/                    ← TVA, IS, IR, CNSS, amortissements, paie
│   ├── plan_comptable/          ← Plan Comptable Marocain (95 comptes)
│   ├── guide_controle_fiscal.md ← Checklist 20 points pour contrôle DGI
│   ├── guide_facture_electronique.md ← E-invoicing Maroc 2026 (UBL 2.1)
│   ├── guide_fec_format.md      ← Fichier Écritures Comptables (FEC)
│   ├── guide_esg.md             ← État des Soldes de Gestion (CGNC)
│   ├── tableau_de_bord_kpi.md   ← Indicateurs mensuels et suivi déclaratif
│   ├── calcul_amortissement.md  ← Tableau d'amortissement CGNC
│   └── calcul_cnss_paie.md      ← Fiche de paie, CNSS, IR salaire
├── MODELLES/                    ← ★ TOUS LES DOCUMENTS PRÊTS À L'EMPLOI
│   ├── ADMIN/                   ← Contrats, lettre mission, fiche client, mandat DGI
│   ├── COMMERCIAL/              ← Facture, devis, BL, avoir, proforma, reçu, relance
│   ├── FISCAL/                  ← TVA, IS, IR, CNSS (déclarations)
│   ├── PAIE/                    ← Bulletin de paie, attestation, registre personnel
│   ├── BANQUE/                  ← Rapprochement bancaire mensuel
│   ├── CLOTURE/                 ← Bilan, CPC, ESG, ETIC, inventaire, provisions, PV AG
│   └── REPORTING/               ← KPI, trésorerie, budget, reporting client
├── CLIENTS/                     ← Dossiers clients (admin, factures, banque, fiscal)
├── EXERCICES_FISCAUX/
│   └── 2026/                    ← TVA (12 mois), IS, IR, CNSS, bilans, CPC, liaison
├── TOOLS/
│   ├── gnucash/                 ← Guide config GnuCash Maroc
│   ├── odoo/                    ← Guide config Odoo Maroc
│   └── scripts_python/          ← 4 scripts autonomes
├── TEMPLATES/                   ← Templates HTML additionnels
└── ARCHIVE/
```

## Pour commencer
1. **Lire le manuel**: `_config\manuel_comptabilite_maroc.md` (processus complet)
2. **Scripts Python**: lancez avec Python
   - `invoice_generator.py` — génère factures HTML
   - `morocco_tva_manager.py` — suivi TVA collectée/déductible
   - `client_ledger.py` — gestion clients et grand livre
   - `morocco_is_calculator.py` — calcul IS + acomptes
3. **GnuCash**: voir `TOOLS\gnucash\setup_gnucash_morocco.md`
4. **Odoo**: voir `TOOLS\odoo\setup_odoo_morocco.md`
5. **Modèles de documents**: `MODELLES\` — copier/adapter par client

## Taux Maroc 2026
- TVA: 20% (normal), 14%, 10%, 8%
- IS: 10% (<100K), 20% (100K-1M), 31% (>1M)
- IR: barème progressif 0%-38%
- CNSS: 6.74% salarial / 13.09% patronal
