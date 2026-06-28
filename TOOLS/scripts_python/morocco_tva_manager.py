"""
Gestionnaire TVA Maroc – Calcul des déclarations mensuelles
Permet de suivre la TVA collectée et déductible, générer les déclarations.
"""

from datetime import datetime
import json
import os

DATA_FILE = "tva_data.json"

MONTHS_FR = [
    "Janvier", "Février", "Mars", "Avril", "Mai", "Juin",
    "Juillet", "Août", "Septembre", "Octobre", "Novembre", "Décembre"
]


class TVAManager:
    def __init__(self):
        self.entries = self._load()

    def _load(self):
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        return {"collectee": [], "deductible": []}

    def _save(self):
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(self.entries, f, ensure_ascii=False, indent=2)

    def add_collectee(self, date, client, invoice_ref, montant_ht, taux_tva, montant_tva):
        self.entries["collectee"].append({
            "date": date, "client": client, "facture": invoice_ref,
            "montant_ht": montant_ht, "taux_tva": taux_tva,
            "montant_tva": montant_tva
        })
        self._save()

    def add_deductible(self, date, fournisseur, invoice_ref, montant_ht, taux_tva, montant_tva):
        self.entries["deductible"].append({
            "date": date, "fournisseur": fournisseur, "facture": invoice_ref,
            "montant_ht": montant_ht, "taux_tva": taux_tva,
            "montant_tva": montant_tva
        })
        self._save()

    def report_month(self, year, month):
        m = f"{month:02d}"
        collectee = [e for e in self.entries["collectee"] if e["date"].startswith(f"{year}-{m}")]
        deductible = [e for e in self.entries["deductible"] if e["date"].startswith(f"{year}-{m}")]

        total_collectee = sum(e["montant_tva"] for e in collectee)
        total_deductible = sum(e["montant_tva"] for e in deductible)
        tva_nette = round(total_collectee - total_deductible, 2)

        print(f"\n=== DÉCLARATION TVA - {MONTHS_FR[month-1]} {year} ===")
        print(f"TVA collectée:     {total_collectee:>10.2f} MAD")
        print(f"TVA déductible:    {total_deductible:>10.2f} MAD")
        print(f"{'─' * 40}")
        if tva_nette > 0:
            print(f"TVA NETTE À PAYER: {tva_nette:>10.2f} MAD")
            print(f"Date limite: 18/{month+1}/{year}")
        elif tva_nette < 0:
            print(f"CRÉDIT DE TVA:     {abs(tva_nette):>10.2f} MAD (reportable)")
        else:
            print("TVA neutre – néant")
        return tva_nette

    def annual_summary(self, year):
        print(f"\n=== RÉCAPITULATIF TVA ANNUELLE {year} ===")
        total = 0
        for m in range(1, 13):
            net = self.report_month(year, m)
            total += net
        print(f"{'═' * 40}")
        print(f"SOLDE ANNUEL NET:  {total:>10.2f} MAD")

    def export_csv(self, year, month, filepath=None):
        m = f"{month:02d}"
        collectee = [e for e in self.entries["collectee"] if e["date"].startswith(f"{year}-{m}")]
        deductible = [e for e in self.entries["deductible"] if e["date"].startswith(f"{year}-{m}")]
        if not filepath:
            filepath = f"tva_{year}_{m}.csv"
        with open(filepath, "w", encoding="utf-8") as f:
            f.write("Type,Date,Client/Fournisseur,Facture,MT_HT,Taux_TVA,MT_TVA\n")
            for e in collectee:
                f.write(f"Collectée,{e['date']},{e['client']},{e['facture']},{e['montant_ht']},{e['taux_tva']},{e['montant_tva']}\n")
            for e in deductible:
                f.write(f"Déductible,{e['date']},{e['fournisseur']},{e['facture']},{e['montant_ht']},{e['taux_tva']},{e['montant_tva']}\n")
        print(f"Exporté vers: {filepath}")


def menu():
    mgr = TVAManager()
    while True:
        print("\n=== GESTION TVA MAROC ===")
        print("1. Ajouter TVA collectée")
        print("2. Ajouter TVA déductible")
        print("3. Rapport mensuel")
        print("4. Récapitulatif annuel")
        print("5. Exporter CSV")
        print("6. Quitter")
        choice = input("Choix: ")

        if choice == "1":
            mgr.add_collectee(
                input("Date (YYYY-MM-DD): "), input("Client: "),
                input("N° facture: "), float(input("Montant HT: ")),
                input("Taux TVA (ex: 20%): "), float(input("Montant TVA: "))
            )
        elif choice == "2":
            mgr.add_deductible(
                input("Date (YYYY-MM-DD): "), input("Fournisseur: "),
                input("N° facture: "), float(input("Montant HT: ")),
                input("Taux TVA (ex: 20%): "), float(input("Montant TVA: "))
            )
        elif choice == "3":
            mgr.report_month(int(input("Année: ")), int(input("Mois (1-12): ")))
            mgr.export_csv(int(input("Année: ")), int(input("Mois (1-12): ")))
        elif choice == "4":
            mgr.annual_summary(int(input("Année: ")))
        elif choice == "5":
            mgr.export_csv(int(input("Année: ")), int(input("Mois (1-12): ")))
        elif choice == "6":
            break


if __name__ == "__main__":
    menu()
