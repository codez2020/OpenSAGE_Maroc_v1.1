"""
Gestionnaire de clients et grand livre simplifié – Maroc
"""

import json
import os
from datetime import datetime

CLIENTS_FILE = "clients.json"
TRANSACTIONS_FILE = "transactions.json"


class ClientManager:
    def __init__(self):
        self.clients = self._load(CLIENTS_FILE)
        self.transactions = self._load(TRANSACTIONS_FILE)

    def _load(self, path):
        if os.path.exists(path):
            with open(path, "r", encoding="utf-8") as f:
                return json.load(f)
        return []

    def _save_clients(self):
        with open(CLIENTS_FILE, "w", encoding="utf-8") as f:
            json.dump(self.clients, f, ensure_ascii=False, indent=2)

    def _save_transactions(self):
        with open(TRANSACTIONS_FILE, "w", encoding="utf-8") as f:
            json.dump(self.transactions, f, ensure_ascii=False, indent=2)

    def add_client(self):
        client = {
            "id": len(self.clients) + 1,
            "nom": input("Nom/Raison sociale: "),
            "ice": input("ICE: "),
            "rc": input("RC: "),
            "patente": input("Patente: "),
            "adresse": input("Adresse: "),
            "ville": input("Ville: "),
            "telephone": input("Téléphone: "),
            "email": input("Email: "),
            "date_creation": datetime.now().strftime("%Y-%m-%d"),
        }
        self.clients.append(client)
        self._save_clients()
        print(f"Client {client['nom']} ajouté (ID: {client['id']})")

    def list_clients(self):
        if not self.clients:
            print("Aucun client enregistré.")
            return
        print(f"\n{'ID':<4} {'Nom':<25} {'ICE':<15} {'Ville':<15}")
        print("-" * 60)
        for c in self.clients:
            print(f"{c['id']:<4} {c['nom']:<25} {c['ice']:<15} {c['ville']:<15}")

    def add_transaction(self):
        self.list_clients()
        client_id = int(input("ID client: "))
        client = next((c for c in self.clients if c["id"] == client_id), None)
        if not client:
            print("Client inconnu.")
            return
        t = {
            "id": len(self.transactions) + 1,
            "client_id": client_id,
            "client_nom": client["nom"],
            "type": input("Type (facture/paiement/avoir): "),
            "reference": input("Référence: "),
            "montant_ht": float(input("Montant HT (MAD): ")),
            "taux_tva": input("Taux TVA: "),
            "montant_ttc": None,
            "date": input("Date (YYYY-MM-DD): ") or datetime.now().strftime("%Y-%m-%d"),
            "statut": "impayé",
        }
        tva_pct = float(t["taux_tva"].replace("%", "")) / 100
        t["montant_ttc"] = round(t["montant_ht"] * (1 + tva_pct), 2)
        self.transactions.append(t)
        self._save_transactions()
        print(f"Transaction enregistrée: {t['reference']} - {t['montant_ttc']} MAD TTC")

    def client_ledger(self):
        self.list_clients()
        cid = int(input("ID client: "))
        txns = [t for t in self.transactions if t["client_id"] == cid]
        if not txns:
            print("Aucune transaction.")
            return
        solde = 0
        print(f"\n{'Date':<12} {'Réf':<18} {'Type':<10} {'Montant TTC':<12} {'Statut':<10}")
        print("-" * 65)
        for t in txns:
            print(f"{t['date']:<12} {t['reference']:<18} {t['type']:<10} {t['montant_ttc']:<12} {t['statut']:<10}")
            if t["type"] == "facture" and t["statut"] == "impayé":
                solde += t["montant_ttc"]
            elif t["type"] == "paiement":
                solde -= t["montant_ttc"]
        print(f"\nSolde impayé: {solde:.2f} MAD")


def menu():
    mgr = ClientManager()
    while True:
        print("\n=== GESTION CLIENTS & GRAND LIVRE ===")
        print("1. Ajouter un client")
        print("2. Lister les clients")
        print("3. Ajouter transaction")
        print("4. Voir le grand livre d'un client")
        print("5. Quitter")
        c = input("Choix: ")
        if c == "1": mgr.add_client()
        elif c == "2": mgr.list_clients()
        elif c == "3": mgr.add_transaction()
        elif c == "4": mgr.client_ledger()
        elif c == "5": break


if __name__ == "__main__":
    menu()
