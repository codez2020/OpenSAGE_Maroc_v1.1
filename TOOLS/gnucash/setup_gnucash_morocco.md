# GnuCash – Configuration Maroc

## Installation
1. Télécharger: https://www.gnucash.org/download.phtml
2. Installer (version Windows)
3. Lancer GnuCash

## Configuration initiale
1. **Fichier > Nouveau fichier**
2. Choisir la devise: **MAD (Dirham marocain)**
3. Choisir **"Plan comptable général marocain"** (si disponible) ou importer le fichier CSV depuis `_config\plan_comptable\plan_comptable_morocain.csv`

   Sinon, créer manuellement les comptes principaux:
   - Actif (Classe 2, 3, 4, 5)
   - Passif (Classe 1, 4)
   - Charges (Classe 6)
   - Produits (Classe 7)

## Import du plan comptable
1. **Fichier > Importer > Comptes**
2. Sélectionner le fichier `_config\plan_comptable\plan_comptable_morocain.csv`
3. Mapper les colonnes: Numero → Code, Intitule → Nom, Type → Type

## TVA
- Créer des comptes TVA sous **Passif > TVA due (4511)** et **Actif > TVA récupérable (4512)**
- Configurer les taux: 20%, 14%, 10%, 8%

## Taxes marocaines
- **IS (Impôt sur les Sociétés)**: Compte 4521
- **IR (Impôt sur le Revenu)**: Compte 4531
- **CNSS**: Compte 4411
- **AMO**: Compte 4421
- **Taxe professionnelle**: Compte 4541

## Rapports utiles
- **Grand livre** → pour chaque client/fournisseur
- **Balance** → vue d'ensemble des comptes
- **TVA** → déclaration périodique
- **Bilan (CPC)** → fin d'exercice

## Sauvegarde
- Fichier > Enregistrer sous → Sauvegarder dans `CLIENTS\[CLIENT]\...`
- Faire une sauvegarde mensuelle
