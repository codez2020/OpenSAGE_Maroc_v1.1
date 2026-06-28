# Odoo – Configuration Maroc

## Installation (Windows)

### Option 1: Odoo Community via Windows Installer
1. Télécharger: https://www.odoo.com/page/download
2. Choisir **Odoo 17 Community** (ou dernière version stable)
3. L'installateur inclut: PostgreSQL, Python, Node.js
4. Suivre l'assistant d'installation

### Option 2: Odoo via Docker (recommandé si Docker disponible)
```bash
docker run -d -p 8069:8069 --name odoo odoo:17
```

## Configuration Maroc

### Localisation Maroc
1. Aller dans **Applications** → Activer le mode développeur (Paramètres > Activer mode développeur)
2. Installer le module: **Comptabilité**
3. Installer la localisation marocaine:
   - Aller dans **Applications** > Rechercher "Maroc" ou "Morocco"
   - Installer: **Morocco - Accounting** (si disponible dans la communauté)
   - Sinon, configurer manuellement:

### Configuration manuelle
1. **Comptabilité > Configuration > Paramètres**
   - Devise: **MAD** (Dirham marocain)
   - TVA: Ajouter les taux marocains (20%, 14%, 10%, 8%, 0%)
   
2. **Plan comptable**
   - Importer `_config\plan_comptable\plan_comptable_morocain.csv`
   - Comptabilité > Configuration > Plan comptable > Importer

3. **TVA Maroc**
   - Configurer les taxes sous Comptabilité > Configuration > Taxes
   - Créer les taxes avec les bons comptes de TVA (4511, 4512)

4. **Déclarations**
   - Comptabilité > Rapports > Déclaration TVA
   - Configurer le format marocain

5. **Société**
   - Paramètres > Société
   - Remplir: ICE, RC, Patente, CNSS, IF

### Modules utiles additionnels
- **Facturation** (invoicing)
- **Dépenses** (expenses)
- **Contacts** (CRM)
- **Projets** (project)

## Sauvegarde
- Sauvegarder régulièrement via: Paramètres > Sauvegarde
- Ou via PostgreSQL: `pg_dump odoo_db > backup.sql`

## Ressources
- Module Maroc Odoo Community: https://apps.odoo.com/apps/modules/17.0/l10n_ma/
- Documentation Odoo: https://www.odoo.com/documentation/
