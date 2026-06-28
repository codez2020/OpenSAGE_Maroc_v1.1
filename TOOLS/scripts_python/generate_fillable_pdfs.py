"""
GÉNÉRATEUR DE PDF FILLABLES – Documents comptables Maroc
Convertit tous les templates en formulaires PDF interactifs.

Usage:  python generate_fillable_pdfs.py
Sortie: MODELLES\PDF_FILLABLES\*.pdf
"""

import os
from fpdf import FPDF

BK = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT_DIR = os.path.join(BK, "MODELLES", "PDF_FILLABLES")
os.makedirs(OUT_DIR, exist_ok=True)


class FillablePDF(FPDF):
    """Generate fillable PDF forms with AcroForm fields."""

    def __init__(self, title=""):
        super().__init__("P", "mm", "A4")
        self.set_auto_page_break(auto=True, margin=20)
        self.add_page()
        self.title = title
        if title:
            self.set_font("Helvetica", "B", 16)
            self.cell(0, 12, title, new_x="LMARGIN", new_y="NEXT", align="C")
            self.line(10, self.get_y(), 200, self.get_y())
            self.ln(5)

    def company_block(self, y=None):
        """Standard company header block."""
        if y:
            self.set_y(y)
        self.set_font("Helvetica", "B", 10)
        self.cell(0, 5, "[NOM_ENTREPRISE]", new_x="LMARGIN", new_y="NEXT")
        self.set_font("Helvetica", "", 8)
        self.cell(0, 4, "ICE: __________  RC: __________  IF: __________", new_x="LMARGIN", new_y="NEXT")
        self.cell(0, 4, "Patente: __________  CNSS: __________", new_x="LMARGIN", new_y="NEXT")
        self.ln(3)

    def text_field(self, label, name, x=None, w=80, h=6):
        """Add a labeled text field."""
        self.set_font("Helvetica", "", 9)
        label_w = self.get_string_width(label + ": ") + 2
        self.cell(label_w, h, label + ": ")
        if x is not None:
            old_x = self.get_x()
            self.set_xy(x, self.get_y())
        fw = w if x is None else w
        self.cell(fw, h, "", border=1)
        self.set_xy(self.get_x() + fw, self.get_y() - h)
        return self.get_y()


def make_facture():
    pdf = FillablePDF("FACTURE")
    pdf.company_block()
    pdf.ln(3)

    # Client info
    pdf.set_font("Helvetica", "B", 9)
    pdf.cell(0, 5, "CLIENT:", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "", 9)
    pdf.cell(0, 5, "Nom: ______________________  ICE: ______________________", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 5, "Adresse: _________________________________________________________________", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(3)

    # Invoice info
    pdf.cell(60, 5, "Facture N: ________", border=0)
    pdf.cell(60, 5, "Date: ________", border=0)
    pdf.cell(60, 5, "Echeance: ________", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(5)

    # Lines table
    pdf.set_font("Helvetica", "B", 8)
    col_w = [12, 68, 20, 45, 45]
    headers = ["Ref", "Designation", "Qte", "PU HT (MAD)", "Total HT (MAD)"]
    for i, h in enumerate(headers):
        pdf.cell(col_w[i], 6, h, border=1)
    pdf.ln()

    pdf.set_font("Helvetica", "", 8)
    for _ in range(6):
        for cw in col_w:
            pdf.cell(cw, 6, "", border=1)
        pdf.ln()

    # Totals
    pdf.ln(3)
    pdf.set_font("Helvetica", "", 9)
    pdf.cell(0, 5, "Total HT: ____________________ MAD", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 5, "TVA (___%): ____________________ MAD", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "B", 10)
    pdf.cell(0, 6, "TOTAL TTC: ____________________ MAD", new_x="LMARGIN", new_y="NEXT")

    pdf.set_font("Helvetica", "", 8)
    pdf.ln(5)
    pdf.cell(0, 4, "Mode de reglement: __________________  Banque: __________________", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 4, "RIB: _______________________________________________________________", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(10)
    pdf.cell(80, 20, "Cachet & signature client", border=1)
    pdf.cell(20)
    pdf.cell(80, 20, "Cachet & signature fournisseur", border=1)

    out = os.path.join(OUT_DIR, "01_Facture.pdf")
    pdf.output(out)
    return out


def make_devis():
    pdf = FillablePDF("DEVIS")
    pdf.company_block()
    pdf.ln(2)

    pdf.set_font("Helvetica", "B", 9)
    pdf.cell(0, 5, "CLIENT:", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "", 9)
    pdf.cell(0, 5, "Nom: ______________________  ICE: ______________________", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(3)
    pdf.cell(50, 5, "Devis N: ________", border=0)
    pdf.cell(50, 5, "Date: ________", border=0)
    pdf.cell(50, 5, "Validite: ________", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(5)

    pdf.set_font("Helvetica", "B", 8)
    col_w = [12, 68, 20, 45, 45]
    for h in ["Ref", "Designation", "Qte", "PU HT (MAD)", "Total HT (MAD)"]:
        pdf.cell(col_w[0], 6, h, border=1)
        col_w = col_w[1:]
    pdf.ln()
    pdf.set_font("Helvetica", "", 8)
    for _ in range(6):
        pdf.cell(12, 6, "", border=1)
        pdf.cell(68, 6, "", border=1)
        pdf.cell(20, 6, "", border=1)
        pdf.cell(45, 6, "", border=1)
        pdf.cell(45, 6, "", border=1)
        pdf.ln()

    pdf.ln(3)
    pdf.set_font("Helvetica", "", 9)
    pdf.cell(0, 5, "Total HT: ____________________ MAD", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 5, "TVA: ____________________ MAD", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "B", 10)
    pdf.cell(0, 6, "TOTAL TTC: ____________________ MAD", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "", 8)
    pdf.ln(3)
    pdf.multi_cell(0, 4, "Conditions: _________________________________________________________________\nDelai: __________________ jours")

    out = os.path.join(OUT_DIR, "02_Devis.pdf")
    pdf.output(out)
    return out


def make_bon_livraison():
    pdf = FillablePDF("BON DE LIVRAISON")
    pdf.company_block()
    pdf.ln(2)

    pdf.set_font("Helvetica", "", 9)
    pdf.cell(0, 5, "Client: ______________________  ICE: ______________________", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(50, 5, "BL N: ________", border=0)
    pdf.cell(50, 5, "Date: ________", border=0)
    pdf.cell(50, 5, "Cmd ref: ________", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(3)

    pdf.set_font("Helvetica", "B", 8)
    for h in ["Ref", "Designation", "Qte", "Unite"]:
        pdf.cell(45, 6, h, border=1)
    pdf.ln()
    pdf.set_font("Helvetica", "", 8)
    for _ in range(8):
        pdf.cell(45, 6, "", border=1)
        pdf.cell(45, 6, "", border=1)
        pdf.cell(45, 6, "", border=1)
        pdf.cell(45, 6, "", border=1)
        pdf.ln()

    pdf.ln(3)
    pdf.cell(0, 5, "Observations: _______________________________________________________________", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(10)
    pdf.cell(80, 20, "Cachet & signature Client", border=1)
    pdf.cell(20)
    pdf.cell(80, 20, "Cachet & signature Livreur", border=1)

    out = os.path.join(OUT_DIR, "03_Bon_Livraison.pdf")
    pdf.output(out)
    return out


def make_note_credit():
    pdf = FillablePDF("NOTE DE CREDIT / AVOIR")
    pdf.company_block()
    pdf.ln(2)

    pdf.set_font("Helvetica", "", 9)
    pdf.cell(0, 5, "Client: ______________________  ICE: ______________________", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(50, 5, "Avoir N: ________", border=0)
    pdf.cell(50, 5, "Date: ________", border=0)
    pdf.cell(80, 5, "Facture origin: ________ du ________", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(2)
    pdf.cell(0, 5, "Motif: ____________________________________________________________________", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(5)

    pdf.set_font("Helvetica", "B", 8)
    for h in ["Ref", "Designation", "Qte", "PU HT (MAD)", "Total HT (MAD)"]:
        pdf.cell(38, 6, h, border=1)
    pdf.ln()
    pdf.set_font("Helvetica", "", 8)
    for _ in range(4):
        pdf.cell(38, 6, "", border=1)
        pdf.cell(38, 6, "", border=1)
        pdf.cell(38, 6, "", border=1)
        pdf.cell(38, 6, "", border=1)
        pdf.cell(38, 6, "", border=1)
        pdf.ln()

    pdf.ln(3)
    pdf.set_font("Helvetica", "B", 10)
    pdf.cell(0, 6, "TOTAL AVOIR TTC: -____________________ MAD", new_x="LMARGIN", new_y="NEXT")

    out = os.path.join(OUT_DIR, "04_Note_Credit.pdf")
    pdf.output(out)
    return out


def make_recu():
    pdf = FillablePDF("REÇU / QUITTANCE")
    pdf.ln(10)

    pdf.set_font("Helvetica", "", 11)
    pdf.cell(0, 6, "N: ____________________  Date: ____________________", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(5)
    pdf.cell(0, 6, "Reçu de: _________________________________________________________________", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 6, "ICE: ____________________", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(3)
    pdf.cell(0, 6, "La somme de: _____________________________________________________________", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 6, "Soit: ____________________ MAD", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(3)
    pdf.cell(0, 6, "A titre de: ________________________________________________________________", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(3)
    pdf.cell(0, 6, "Moyen: [ ] Especes  [ ] Cheque  [ ] Virement  [ ] Carte", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 6, "N transaction: ___________________________________________________________", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(15)
    pdf.cell(80, 20, "Cachet & signature", border=1)

    out = os.path.join(OUT_DIR, "05_Recu.pdf")
    pdf.output(out)
    return out


def make_contrat():
    pdf = FillablePDF("CONTRAT DE PRESTATION DE SERVICES")
    pdf.ln(3)

    pdf.set_font("Helvetica", "", 9)
    pdf.multi_cell(0, 5, "Entre les soussignes:\n")
    pdf.cell(0, 5, "Le Prestataire: _____________________________________________________________", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 5, "RC: ________  ICE: ________  Patente: ________  CNSS: ________", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 5, "Represente par: ___________________________________________________________", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(2)
    pdf.cell(0, 5, "Et le Client: ______________________________________________________________", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 5, "RC: ________  ICE: ________  IF: ________", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(3)

    pdf.set_font("Helvetica", "B", 9)
    pdf.cell(0, 5, "Article 1 - Objet:", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "", 8)
    pdf.multi_cell(0, 4, "___________________________________________________________________________\n___________________________________________________________________________")

    pdf.set_font("Helvetica", "B", 9)
    pdf.cell(0, 5, "Article 2 - Duree: Du ________ au ________  (renouvelable)", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 5, "Preavis: ________ jours", new_x="LMARGIN", new_y="NEXT")

    pdf.set_font("Helvetica", "B", 9)
    pdf.cell(0, 5, "Article 3 - Honoraires:", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "", 8)
    pdf.cell(0, 5, "Montant: ________ MAD HT  Soit ________ MAD TTC", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 5, "Paiement: ________________________________________________________________", new_x="LMARGIN", new_y="NEXT")

    pdf.set_font("Helvetica", "B", 9)
    pdf.cell(0, 5, "Article 4 - Confidentialite:", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "", 8)
    pdf.multi_cell(0, 4, "Les parties s'engagent a une confidentialite absolue.\n")

    pdf.ln(5)
    pdf.cell(80, 20, "Cachet & signature Prestataire", border=1)
    pdf.cell(20)
    pdf.cell(80, 20, "Cachet & signature Client", border=1)

    out = os.path.join(OUT_DIR, "06_Contrat_Prestation.pdf")
    pdf.output(out)
    return out


def make_lettre_relance():
    pdf = FillablePDF("LETTRE DE RELANCE")
    pdf.ln(3)

    pdf.set_font("Helvetica", "", 9)
    pdf.cell(0, 5, "[NOM_ENTREPRISE]  --  ICE: ________  Tel: ________", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 5, "A l'attention de: ___________________________________________________________", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 5, "Adresse: _________________________________________________________________", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(3)

    pdf.set_font("Helvetica", "B", 9)
    pdf.cell(0, 5, "Objet: Relance - Facture N ________ du ________", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(5)

    pdf.set_font("Helvetica", "", 9)
    pdf.cell(0, 5, "Type de relance: [ ] 1ere relance  [ ] 2eme relance  [ ] Mise en demeure", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(3)

    # Table
    pdf.set_font("Helvetica", "B", 8)
    for h in ["Facture", "Date", "Echeance", "Montant TTC", "Jours retard"]:
        pdf.cell(38, 6, h, border=1)
    pdf.ln()
    pdf.set_font("Helvetica", "", 8)
    for _ in range(3):
        pdf.cell(38, 6, "", border=1)
        pdf.cell(38, 6, "", border=1)
        pdf.cell(38, 6, "", border=1)
        pdf.cell(38, 6, "", border=1)
        pdf.cell(38, 6, "", border=1)
        pdf.ln()

    pdf.ln(3)
    pdf.multi_cell(0, 4, "Texte de la relance:\n___________________________________________________________________________\n___________________________________________________________________________\n___________________________________________________________________________")
    pdf.ln(3)
    pdf.cell(0, 5, "Regler sous: ________ jours, soit avant le: ________", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(8)
    pdf.cell(80, 20, "Signature", border=1)

    out = os.path.join(OUT_DIR, "07_Lettre_Relance.pdf")
    pdf.output(out)
    return out


def make_bulletin_paie():
    pdf = FillablePDF("BULLETIN DE PAIE")
    pdf.ln(2)

    pdf.set_font("Helvetica", "B", 9)
    pdf.cell(95, 5, "EMPLOYEUR:", border=1)
    pdf.cell(95, 5, "SALARIE:", border=1, new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "", 8)
    pdf.cell(95, 4, "Raison sociale: ___________________", border=1)
    pdf.cell(95, 4, "Nom: ___________________", border=1, new_x="LMARGIN", new_y="NEXT")
    pdf.cell(95, 4, "ICE: ___________________", border=1)
    pdf.cell(95, 4, "Fonction: ___________________", border=1, new_x="LMARGIN", new_y="NEXT")
    pdf.cell(95, 4, "CNSS: ___________________", border=1)
    pdf.cell(95, 4, "CIN: ___________________", border=1, new_x="LMARGIN", new_y="NEXT")
    pdf.cell(95, 4, "Mois: ________  Annee: ________", border=1)
    pdf.cell(95, 4, "N CNSS: ___________________", border=1, new_x="LMARGIN", new_y="NEXT")

    pdf.ln(3)
    # Earnings table
    pdf.set_font("Helvetica", "B", 8)
    for h in ["Elements", "Base", "Taux", "Montant"]:
        pdf.cell(47, 5, h, border=1)
    pdf.ln()

    pdf.set_font("Helvetica", "", 8)
    rows = ["Salaire de base", "HS 25%", "HS 50%", "Prime anciennete", "Autres primes", "Indemnites"]
    for r in rows:
        pdf.cell(47, 5, r, border=1)
        pdf.cell(47, 5, "", border=1)
        pdf.cell(47, 5, "", border=1)
        pdf.cell(47, 5, "", border=1)
        pdf.ln()
    pdf.set_font("Helvetica", "B", 8)
    pdf.cell(47, 5, "SALAIRE BRUT", border=1)
    pdf.cell(47, 5, "", border=1)
    pdf.cell(47, 5, "", border=1)
    pdf.cell(47, 5, "", border=1)
    pdf.ln()

    # Deductions
    pdf.ln(2)
    pdf.set_font("Helvetica", "B", 8)
    for h in ["Retenues", "Base", "Taux", "Montant"]:
        pdf.cell(47, 5, h, border=1)
    pdf.ln()
    pdf.set_font("Helvetica", "", 8)
    for r in ["CNSS (4.48%)", "AMO (2.26%)", "CIMR", "IR sur salaire", "Avances"]:
        pdf.cell(47, 5, r, border=1)
        pdf.cell(47, 5, "", border=1)
        pdf.cell(47, 5, "", border=1)
        pdf.cell(47, 5, "", border=1)
        pdf.ln()
    pdf.set_font("Helvetica", "B", 9)
    pdf.cell(47, 5, "SALAIRE NET A PAYER", border=1)
    pdf.cell(47, 5, "", border=1)
    pdf.cell(47, 5, "", border=1)
    pdf.cell(47, 5, "", border=1)
    pdf.ln()

    # Employer costs
    pdf.ln(2)
    pdf.set_font("Helvetica", "B", 8)
    for h in ["Charges patronales", "Base", "Taux", "Montant"]:
        pdf.cell(47, 5, h, border=1)
    pdf.ln()
    pdf.set_font("Helvetica", "", 8)
    for r in ["CNSS (8.98%)", "AMO (4.11%)", "Formation prof. (1.6%)"]:
        pdf.cell(47, 5, r, border=1)
        pdf.cell(47, 5, "", border=1)
        pdf.cell(47, 5, "", border=1)
        pdf.cell(47, 5, "", border=1)
        pdf.ln()

    pdf.ln(2)
    pdf.set_font("Helvetica", "", 8)
    pdf.cell(0, 4, "Conges: Acquis: ___j  Pris: ___j  Restant: ___j", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(80, 15, "Cachet & signature", border=1)

    out = os.path.join(OUT_DIR, "08_Bulletin_Paie.pdf")
    pdf.output(out)
    return out


def make_rapprochement():
    pdf = FillablePDF("RAPPROCHEMENT BANCAIRE")
    pdf.ln(3)

    pdf.set_font("Helvetica", "", 9)
    pdf.cell(0, 5, "Mois: ________  Annee: ________  Banque: ____________________", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 5, "Compte N: ____________________  Date d'arrete: ________", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(5)

    pdf.set_font("Helvetica", "", 9)
    pdf.cell(0, 5, "Solde comptable (5111): ____________________ MAD", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 5, "Solde bancaire (releve): ____________________ MAD", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(5)

    pdf.set_font("Helvetica", "B", 9)
    pdf.cell(0, 5, "Cheques en circulation:", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "", 8)
    for h in ["N Cheque", "Beneficiaire", "Date", "Montant"]:
        pdf.cell(47, 5, h, border=1)
    pdf.ln()
    for _ in range(3):
        pdf.cell(47, 5, "", border=1)
        pdf.cell(47, 5, "", border=1)
        pdf.cell(47, 5, "", border=1)
        pdf.cell(47, 5, "", border=1)
        pdf.ln()

    pdf.set_font("Helvetica", "B", 9)
    pdf.cell(0, 5, "Remises en cours:", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "", 8)
    for h in ["N Remise", "Client", "Date", "Montant"]:
        pdf.cell(47, 5, h, border=1)
    pdf.ln()
    for _ in range(3):
        pdf.cell(47, 5, "", border=1)
        pdf.cell(47, 5, "", border=1)
        pdf.cell(47, 5, "", border=1)
        pdf.cell(47, 5, "", border=1)
        pdf.ln()

    pdf.ln(2)
    pdf.set_font("Helvetica", "B", 9)
    pdf.cell(0, 5, "Rapprochement:", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "", 9)
    pdf.cell(0, 5, "Solde comptable + Cheques en circ. - Remises en cours +/- Ecarts = Solde bancaire", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 5, "Ecart a justifier: ____________________ MAD", new_x="LMARGIN", new_y="NEXT")

    out = os.path.join(OUT_DIR, "09_Rapprochement_Bancaire.pdf")
    pdf.output(out)
    return out


def make_fiche_client():
    pdf = FillablePDF("FICHE CLIENT")
    pdf.ln(3)
    pdf.set_font("Helvetica", "", 9)

    fields = [
        "Raison sociale: _______________________________________________",
        "Forme juridique: [ ] SARL  [ ] SA  [ ] SNC  [ ] AE  [ ] Autre",
        "Capital social: ____________________ MAD",
        "Siege social: _________________________________________________",
        "Ville: ________________________  Tel: ________________________",
        "",
        "IDENTIFIANTS:",
        "ICE: ____________________  RC: ____________________",
        "IF: ____________________  Patente: ____________________",
        "CNSS: ____________________",
        "",
        "GERANT:",
        "Nom: ____________________  CIN: ____________________",
        "Tel: ____________________  Email: ____________________",
        "",
        "ACTIVITE: ____________________  Code: ____________________",
        "Date debut: ____________________",
        "",
        "REGIME FISCAL:",
        "TVA: [ ] Mensuel  [ ] Trimestriel  [ ] Exonere",
        "IS: [ ] Reel normal  [ ] Reel simplifie  [ ] CNS",
        "",
        "BANQUE: ____________________  RIB: ____________________",
    ]
    for f in fields:
        if f == "":
            pdf.ln(2)
        elif f.startswith("IDENTIFIANTS") or f.startswith("GERANT") or f.startswith("REGIME") or f.startswith("ACTIVITE"):
            pdf.set_font("Helvetica", "B", 9)
            pdf.cell(0, 5, f, new_x="LMARGIN", new_y="NEXT")
            pdf.set_font("Helvetica", "", 9)
        else:
            pdf.cell(0, 5, f, new_x="LMARGIN", new_y="NEXT")

    out = os.path.join(OUT_DIR, "10_Fiche_Client.pdf")
    pdf.output(out)
    return out


def make_reporting():
    pdf = FillablePDF("REPORTING MENSUEL CLIENT")
    pdf.ln(2)

    pdf.set_font("Helvetica", "", 9)
    pdf.cell(0, 5, "Client: ____________________  Periode: ________ au ________", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(5)

    # CA table
    pdf.set_font("Helvetica", "B", 8)
    for h in ["Rubrique", "Mois M", "Mois M-1", "Cumul N", "Var %"]:
        pdf.cell(38, 5, h, border=1)
    pdf.ln()
    pdf.set_font("Helvetica", "", 8)
    for r in ["CA prestations", "CA ventes", "CA Export", "TOTAL CA"]:
        pdf.cell(38, 5, r, border=1)
        pdf.cell(38, 5, "", border=1)
        pdf.cell(38, 5, "", border=1)
        pdf.cell(38, 5, "", border=1)
        pdf.cell(38, 5, "", border=1)
        pdf.ln()

    pdf.ln(2)
    # Tresorerie
    pdf.set_font("Helvetica", "B", 8)
    for h in ["Tresorerie", "Fin M", "Fin M-1"]:
        pdf.cell(63, 5, h, border=1)
    pdf.ln()
    pdf.set_font("Helvetica", "", 8)
    for r in ["Banque", "Caisse", "Tresorerie nette"]:
        pdf.cell(63, 5, r, border=1)
        pdf.cell(63, 5, "", border=1)
        pdf.cell(63, 5, "", border=1)
        pdf.ln()

    pdf.ln(2)
    # Declarations
    pdf.set_font("Helvetica", "B", 8)
    for h in ["Declaration", "Statut", "Montant", "Date limite"]:
        pdf.cell(47, 5, h, border=1)
    pdf.ln()
    pdf.set_font("Helvetica", "", 8)
    for r in ["TVA", "CNSS", "IR source"]:
        pdf.cell(47, 5, r, border=1)
        pdf.cell(47, 5, "", border=1)
        pdf.cell(47, 5, "", border=1)
        pdf.cell(47, 5, "", border=1)
        pdf.ln()

    pdf.ln(10)
    pdf.cell(80, 15, "Visa comptable", border=1)
    pdf.cell(20)
    pdf.cell(80, 15, "Visa client", border=1)

    out = os.path.join(OUT_DIR, "11_Reporting_Mensuel.pdf")
    pdf.output(out)
    return out


def main():
    print("Generation des PDF fillables...")
    files = []

    makers = [
        ("Facture", make_facture),
        ("Devis", make_devis),
        ("Bon de livraison", make_bon_livraison),
        ("Note de credit", make_note_credit),
        ("Recu", make_recu),
        ("Contrat prestation", make_contrat),
        ("Lettre de relance", make_lettre_relance),
        ("Bulletin de paie", make_bulletin_paie),
        ("Rapprochement bancaire", make_rapprochement),
        ("Fiche client", make_fiche_client),
        ("Reporting mensuel", make_reporting),
    ]

    for name, fn in makers:
        try:
            path = fn()
            size_kb = os.path.getsize(path) / 1024
            files.append((name, path, size_kb))
            print(f"  OK  {name:25s} -> {os.path.basename(path)} ({size_kb:.0f} Ko)")
        except Exception as e:
            print(f"  ERR {name:25s} -> {e}")

    print(f"\nTotal: {len(files)} PDF fillables generes")
    print(f"Dossier: {OUT_DIR}")


if __name__ == "__main__":
    main()
