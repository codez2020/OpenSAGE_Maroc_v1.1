"""Seed TemaTech Solutions SARL - donnees exemple reelles."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from core.database import get_connection

def seed():
    conn = get_connection()
    c = conn.cursor()

    # ── 1. Société ──────────────────────────────────
    c.execute("""UPDATE company SET
        name='TemaTech Solutions SARL',
        address='123 Avenue Mohammed V, Bureau 7',
        city='Casablanca',
        phone='+212 522 12 34 56',
        email='contact@tematech.ma',
        ice='123456789000012',
        rc='467892',
        if_fiscal='34567891',
        patente='56789012',
        cnss='98765432',
        capital=10000.00,
        juridical_form='SARL',
        bank_name='Attijariwafa Bank',
        bank_rib='12345678901234567890123456'
        WHERE id=1
    """)
    print("[OK] Societe: TemaTech Solutions SARL (capital 10 000 MAD)")

    # ── 2. Capital social (ecriture unique) ──────────
    # Apport en numeraire: Caisse 10 000 / Capital social 10 000
    c.execute("""INSERT INTO ecritures (journal_code,journal_name,ecriture_num,ecriture_date,
        compte_num,compte_name,piece_ref,piece_date,libelle,debit,credit)
        VALUES ('CA','Capital',1,'2026-01-02','5311','Caisse','AP-2026-001','2026-01-02',
                'Apport capital TemaTech Solutions SARL',10000,0)""")
    c.execute("""INSERT INTO ecritures (journal_code,journal_name,ecriture_num,ecriture_date,
        compte_num,compte_name,piece_ref,piece_date,libelle,debit,credit)
        VALUES ('CA','Capital',1,'2026-01-02','1111','Capital social','AP-2026-001','2026-01-02',
                'Apport capital TemaTech Solutions SARL',0,10000)""")
    print("[OK] Capital: 10 000 MAD (Caisse / Capital social)")
    print("      Associes: Karim(15%), Zakaria(15%), Mohamed(15%)")

    # ── 3. Employes + bulletins juin 2026 ────────────
    employees = [
        ("Abderrahim","AB123456","CNSS001","Ouvrier","2024-01-15",4000,
         4000,0,179.20,90.40,123.04,0,3607.36,359.20,164.40,64.00,4587.60),
        ("Badr","BB789012","CNSS002","Ouvrier","2024-03-01",3500,
         3500,0,156.80,79.10,76.41,0,3187.69,314.30,143.85,56.00,4014.15),
        ("Achraf","AC345678","CNSS003","Ouvrier","2025-06-01",1500,
         1500,0,67.20,33.90,0,0,1398.90,134.70,61.65,24.00,1720.35),
        ("Ali","AL901234","CNSS004","Ouvrier","2024-09-01",3500,
         3500,0,156.80,79.10,76.41,0,3187.69,314.30,143.85,56.00,4014.15),
        ("Momo","MO567890","CNSS005","Ouvrier","2025-02-01",3500,
         3500,0,156.80,79.10,76.41,0,3187.69,314.30,143.85,56.00,4014.15),
    ]

    c.execute("DELETE FROM paie_bulletins WHERE mois=6 AND annee=2026")

    for (name,cin,cnss_num,fonction,date_entree,salaire_base,
         brut,avances,cnss,amo,ir,prime_anciennete,net,
         cnss_pat,amo_pat,fp,cout) in employees:
        c.execute("""INSERT INTO paie_bulletins
            (employe_name,cin,cnss_num,fonction,date_entree,
             mois,annee,salaire_base,salaire_brut,prime_anciennete,
             cnss_salarial,amo_salarial,ir_salaire,avances,net_a_payer,
             cnss_patronal,amo_patronal,formation_pro,cout_total,statut)
            VALUES (?,?,?,?,?,
                    6,2026,?,?,?,
                    ?,?,?,?,?,
                    ?,?,?,?,'Valide')""",
            (name,cin,cnss_num,fonction,date_entree,
             salaire_base,brut,prime_anciennete,
             cnss,amo,ir,avances,net,
             cnss_pat,amo_pat,fp,cout))
        print(f"  [Paie] {name}: {net:>8.2f} MAD net (brut {brut})")

    conn.commit()
    conn.close()

    print("\n[SUCCES] Donnees TemaTech Solutions SARL injectees !")
    print("  5 bulletins de paie (juin 2026) prêts")
    print("  Capital 10 000 MAD enregistre")
    print("  3 associes (Karim, Zakaria, Mohamed) a 15% chacun")

if __name__ == "__main__":
    seed()
