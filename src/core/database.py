"""
OpenSAGE Maroc - Database module
SQLite database with complete accounting schema
"""

import sqlite3
import os

_script_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_portable_flag = os.path.join(_script_dir, "PORTABLE.txt")
if os.path.exists(_portable_flag):
    DB_PATH = os.path.join(_script_dir, "data", "accounting.db")
else:
    DB_PATH = os.path.join(os.environ.get("APPDATA", _script_dir), "OpenSAGE_Maroc", "data", "accounting.db")


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    conn.execute("PRAGMA journal_mode=WAL")
    return conn


def init_database():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = get_connection()
    c = conn.cursor()

    c.executescript("""
        CREATE TABLE IF NOT EXISTS company (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL DEFAULT 'Mon Entreprise',
            address TEXT,
            city TEXT,
            phone TEXT,
            email TEXT,
            ice TEXT,
            rc TEXT,
            if_fiscal TEXT,
            patente TEXT,
            cnss TEXT,
            capital REAL DEFAULT 0,
            juridical_form TEXT DEFAULT 'SARL',
            bank_name TEXT,
            bank_rib TEXT,
            currency TEXT DEFAULT 'MAD',
            fiscal_year_start TEXT DEFAULT '01/01',
            fiscal_year_end TEXT DEFAULT '31/12',
            tva_regime TEXT DEFAULT 'Mensuel',
            logo_path TEXT
        );

        CREATE TABLE IF NOT EXISTS plan_comptable (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            account_num TEXT NOT NULL UNIQUE,
            account_name TEXT NOT NULL,
            classe INTEGER,
            account_type TEXT DEFAULT 'Charge',
            is_active INTEGER DEFAULT 1
        );

        CREATE TABLE IF NOT EXISTS clients (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            code TEXT UNIQUE,
            name TEXT NOT NULL,
            ice TEXT,
            rc TEXT,
            if_fiscal TEXT,
            patente TEXT,
            address TEXT,
            city TEXT,
            phone TEXT,
            email TEXT,
            contact_name TEXT,
            credit_limit REAL DEFAULT 0,
            payment_terms TEXT DEFAULT '30 jours',
            tva_rate TEXT DEFAULT '20%',
            is_active INTEGER DEFAULT 1,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS fournisseurs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            code TEXT UNIQUE,
            name TEXT NOT NULL,
            ice TEXT,
            rc TEXT,
            if_fiscal TEXT,
            patente TEXT,
            address TEXT,
            city TEXT,
            phone TEXT,
            email TEXT,
            contact_name TEXT,
            payment_terms TEXT DEFAULT '30 jours',
            is_active INTEGER DEFAULT 1,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS documents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            doc_type TEXT NOT NULL,
            doc_number TEXT NOT NULL,
            doc_date TEXT NOT NULL,
            due_date TEXT,
            client_id INTEGER,
            fournisseur_id INTEGER,
            reference TEXT,
            total_ht REAL DEFAULT 0,
            total_tva REAL DEFAULT 0,
            total_ttc REAL DEFAULT 0,
            tva_rate TEXT DEFAULT '20%',
            status TEXT DEFAULT 'Brouillon',
            notes TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (client_id) REFERENCES clients(id),
            FOREIGN KEY (fournisseur_id) REFERENCES fournisseurs(id)
        );

        CREATE TABLE IF NOT EXISTS document_lines (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            doc_id INTEGER NOT NULL,
            line_num INTEGER DEFAULT 1,
            reference TEXT,
            description TEXT,
            quantity REAL DEFAULT 1,
            unit_price REAL DEFAULT 0,
            tva_rate TEXT DEFAULT '20%',
            total_ht REAL DEFAULT 0,
            total_tva REAL DEFAULT 0,
            total_ttc REAL DEFAULT 0,
            FOREIGN KEY (doc_id) REFERENCES documents(id) ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS ecritures (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            journal_code TEXT NOT NULL,
            journal_name TEXT,
            ecriture_num INTEGER,
            ecriture_date TEXT NOT NULL,
            compte_num TEXT NOT NULL,
            compte_name TEXT,
            piece_ref TEXT,
            piece_date TEXT,
            libelle TEXT,
            debit REAL DEFAULT 0,
            credit REAL DEFAULT 0,
            doc_id INTEGER,
            lettrage TEXT,
            FOREIGN KEY (compte_num) REFERENCES plan_comptable(account_num)
        );

        CREATE TABLE IF NOT EXISTS banque_releves (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            bank_name TEXT,
            compte_num TEXT,
            releve_date TEXT,
            solde_debut REAL,
            solde_fin REAL,
            rapproche_date TEXT,
            statut TEXT DEFAULT 'A rapprocher',
            notes TEXT
        );

        CREATE TABLE IF NOT EXISTS banque_operations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            releve_id INTEGER,
            operation_date TEXT,
            libelle TEXT,
            montant REAL,
            type TEXT,
            pointe INTEGER DEFAULT 0,
            FOREIGN KEY (releve_id) REFERENCES banque_releves(id)
        );

        CREATE TABLE IF NOT EXISTS tva_declarations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            periode TEXT,
            annee INTEGER,
            mois INTEGER,
            tva_collectee REAL DEFAULT 0,
            tva_deductible REAL DEFAULT 0,
            tva_nette REAL DEFAULT 0,
            statut TEXT DEFAULT 'Brouillon',
            date_limite TEXT,
            date_depot TEXT,
            notes TEXT
        );

        CREATE TABLE IF NOT EXISTS paie_bulletins (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            employe_name TEXT NOT NULL,
            cin TEXT,
            cnss_num TEXT,
            fonction TEXT,
            date_entree TEXT,
            mois INTEGER,
            annee INTEGER,
            salaire_base REAL DEFAULT 0,
            hs_25 REAL DEFAULT 0,
            hs_50 REAL DEFAULT 0,
            prime_anciennete REAL DEFAULT 0,
            autres_primes REAL DEFAULT 0,
            indemnites REAL DEFAULT 0,
            salaire_brut REAL DEFAULT 0,
            cnss_salarial REAL DEFAULT 0,
            amo_salarial REAL DEFAULT 0,
            cimr REAL DEFAULT 0,
            ir_salaire REAL DEFAULT 0,
            avances REAL DEFAULT 0,
            net_a_payer REAL DEFAULT 0,
            cnss_patronal REAL DEFAULT 0,
            amo_patronal REAL DEFAULT 0,
            formation_pro REAL DEFAULT 0,
            cout_total REAL DEFAULT 0,
            statut TEXT DEFAULT 'Brouillon'
        );

        CREATE TABLE IF NOT EXISTS exercices (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            annee INTEGER NOT NULL UNIQUE,
            date_debut TEXT,
            date_fin TEXT,
            cloture INTEGER DEFAULT 0,
            date_cloture TEXT
        );

        INSERT OR IGNORE INTO exercices (annee, date_debut, date_fin) VALUES (2026, '2026-01-01', '2026-12-31');

        INSERT OR IGNORE INTO company (id, name) VALUES (1, 'Mon Entreprise');
    """)

    # Insert standard PCM plan comptable if empty
    count = c.execute("SELECT COUNT(*) FROM plan_comptable").fetchone()[0]
    if count == 0:
        _init_pcm(c)

    conn.commit()
    conn.close()


def _init_pcm(c):
    """Initialize Plan Comptable Marocain."""
    accounts = [
        # Classe 1 - Passif
        ("1111", "Capital social", 1, "Passif"),
        ("1121", "Prime d'émission", 1, "Passif"),
        ("1131", "Réserves légales", 1, "Passif"),
        ("1141", "Réserves statutaires", 1, "Passif"),
        ("1151", "Report à nouveau", 1, "Passif"),
        ("1161", "Résultat de l'exercice", 1, "Passif"),
        ("1411", "Emprunts bancaires", 1, "Passif"),
        ("1511", "Provisions pour litiges", 1, "Passif"),
        ("1611", "Dettes de crédit-bail", 1, "Passif"),
        # Classe 2 - Actif
        ("2111", "Terrains", 2, "Actif"),
        ("2121", "Constructions", 2, "Actif"),
        ("2132", "Matériel et outillage", 2, "Actif"),
        ("2141", "Matériel de transport", 2, "Actif"),
        ("2151", "Mobilier de bureau", 2, "Actif"),
        ("2152", "Matériel informatique", 2, "Actif"),
        ("2211", "Frais d'établissement", 2, "Actif"),
        ("2221", "Brevets et licences", 2, "Actif"),
        ("2311", "Titres de participation", 2, "Actif"),
        # Classe 3 - Stocks
        ("3111", "Marchandises", 3, "Actif"),
        ("3121", "Matières premières", 3, "Actif"),
        ("3131", "Produits finis", 3, "Actif"),
        # Classe 4 - Tiers
        ("4111", "Fournisseurs", 4, "Passif"),
        ("4211", "Clients", 4, "Actif"),
        ("4241", "Clients douteux", 4, "Actif"),
        ("4311", "Personnel", 4, "Passif"),
        ("4411", "CNSS", 4, "Passif"),
        ("4421", "AMO", 4, "Passif"),
        ("4511", "TVA due", 4, "Passif"),
        ("4512", "TVA récupérable", 4, "Actif"),
        ("4521", "IS exigible", 4, "Passif"),
        ("4531", "IR retenue à la source", 4, "Passif"),
        ("4541", "Taxe professionnelle", 4, "Passif"),
        ("4611", "Associés - comptes courants", 4, "Passif"),
        ("4711", "Débiteurs divers", 4, "Actif"),
        ("4721", "Créditeurs divers", 4, "Passif"),
        ("4811", "Charges constatées d'avance", 4, "Actif"),
        ("4821", "Produits constatés d'avance", 4, "Passif"),
        ("4911", "Provision clients", 4, "Passif"),
        # Classe 5 - Trésorerie
        ("5111", "Banque", 5, "Actif"),
        ("5121", "Banque épargne", 5, "Actif"),
        ("5141", "Banque devises", 5, "Actif"),
        ("5311", "Caisse", 5, "Actif"),
        ("5411", "Régies d'avance", 5, "Actif"),
        # Classe 6 - Charges
        ("6111", "Achats de marchandises", 6, "Charge"),
        ("6311", "Achats de fournitures", 6, "Charge"),
        ("6411", "Loyers", 6, "Charge"),
        ("6421", "Entretien et réparations", 6, "Charge"),
        ("6431", "Primes d'assurances", 6, "Charge"),
        ("6441", "Honoraires", 6, "Charge"),
        ("6451", "Publicité", 6, "Charge"),
        ("6461", "Transports", 6, "Charge"),
        ("6471", "Déplacements et missions", 6, "Charge"),
        ("6481", "Télécommunications", 6, "Charge"),
        ("6491", "Services bancaires", 6, "Charge"),
        ("6511", "Taxe professionnelle", 6, "Charge"),
        ("6611", "Rémunérations brutes", 6, "Charge"),
        ("6621", "Charges CNSS patronales", 6, "Charge"),
        ("6631", "Charges AMO patronales", 6, "Charge"),
        ("6711", "Dotations aux amortissements", 6, "Charge"),
        ("6721", "Dotations aux provisions", 6, "Charge"),
        ("6911", "Intérêts des emprunts", 6, "Charge"),
        ("6931", "Pertes de change", 6, "Charge"),
        # Classe 7 - Produits
        ("7111", "Ventes de marchandises", 7, "Produit"),
        ("7121", "Ventes à l'export", 7, "Produit"),
        ("7311", "Prestations de services", 7, "Produit"),
        ("7411", "Produits accessoires", 7, "Produit"),
        ("7611", "Subventions d'exploitation", 7, "Produit"),
        ("7911", "Intérêts et produits financiers", 7, "Produit"),
        ("7921", "Gains de change", 7, "Produit"),
        # Comptes d'amortissements
        ("2812", "Amort. constructions", 2, "Actif"),
        ("2813", "Amort. matériel", 2, "Actif"),
        ("2815", "Amort. mobilier", 2, "Actif"),
        ("2822", "Amort. frais établissement", 2, "Actif"),
    ]
    c.executemany(
        "INSERT OR IGNORE INTO plan_comptable (account_num, account_name, classe, account_type) VALUES (?, ?, ?, ?)",
        accounts
    )
