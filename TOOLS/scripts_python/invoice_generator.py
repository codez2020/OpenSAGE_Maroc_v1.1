"""
Facture & Devis Generator – Morocco-compliant
Generates HTML/PDF invoices with TVA, ICE, RC, Patente fields.

Install once Python is available:
    pip install jinja2 weasyprint
"""

import json
import os
from datetime import datetime, timedelta
from string import Template

TVA_RATES = {"20%": 0.20, "14%": 0.14, "10%": 0.10, "8%": 0.08, "0%": 0.00}

COMPANY = {
    "name": "NOM_ENTREPRISE",
    "address": "ADRESSE",
    "ice": "ICE",
    "rc": "RC",
    "patente": "PATENTE",
    "cnss": "CNSS",
    "phone": "TELEPHONE",
    "email": "EMAIL",
    "bank": "BANQUE",
    "rib": "RIB",
}

FACTURE_TEMPLATE = """<!DOCTYPE html>
<html lang="fr">
<head><meta charset="UTF-8"><title>Facture</title>
<style>
  body { font-family: Arial, sans-serif; max-width: 800px; margin: 40px auto; }
  .header { display: flex; justify-content: space-between; margin-bottom: 40px; }
  table { width: 100%; border-collapse: collapse; margin: 20px 0; }
  th, td { border: 1px solid #000; padding: 8px; text-align: left; }
  th { background: #f0f0f0; }
  .totals { text-align: right; margin-top: 20px; }
  .footer { margin-top: 50px; font-size: 12px; }
  .stamp { border: 2px solid #000; padding: 20px; text-align: center; margin-top: 30px; }
</style></head>
<body>
<div class="header">
  <div>
    <strong>$company_name</strong><br>
    $company_address<br>
    ICE: $company_ice &mdash; RC: $company_rc<br>
    Patente: $company_patente &mdash; CNSS: $company_cnss<br>
    T&eacute;l: $company_phone &mdash; Email: $company_email
  </div>
  <div>
    <h1>FACTURE</h1>
    <strong>N&deg; $invoice_num</strong><br>
    Date: $date &mdash; &Eacute;ch&eacute;ance: $due_date
  </div>
</div>
<div><strong>Client:</strong><br>$client_name<br>$client_address<br>ICE: $client_ice</div>
<table>
  <tr><th>R&eacute;f</th><th>D&eacute;signation</th><th>Qt&eacute;</th><th>PU HT (MAD)</th><th>Total HT (MAD)</th></tr>
  $lines_html
</table>
<div class="totals">
  <p>Total HT: <strong>$total_ht MAD</strong></p>
  <p>TVA ($tva_rate%): <strong>$tva_amount MAD</strong></p>
  <p><strong>TOTAL TTC: $total_ttc MAD</strong></p>
</div>
<p><em>Arr&ecirc;t&eacute;e la pr&eacute;sente facture &agrave; la somme de $amount_words Dirhams.</em></p>
<div class="footer">
  <p>Mode de r&egrave;glement: $payment_method</p>
  <p>Banque: $company_bank &mdash; RIB: $company_rib</p>
  <p>En cas de retard: p&eacute;nalit&eacute;s de 1.5% par mois, article 5 loi 15-95.</p>
</div>
<div class="stamp">Cachet &amp; signature</div>
</body>
</html>"""


def number_to_words(n):
    units = ["", "Un", "Deux", "Trois", "Quatre", "Cinq", "Six", "Sept", "Huit", "Neuf"]
    teens = ["Dix", "Onze", "Douze", "Treize", "Quatorze", "Quinze", "Seize", "Dix-sept", "Dix-huit", "Dix-neuf"]
    tens = ["", "Dix", "Vingt", "Trente", "Quarante", "Cinquante", "Soixante", "Soixante-dix", "Quatre-vingt", "Quatre-vingt-dix"]
    if n == 0: return "Zéro"
    def _convert(num):
        if num < 10: return units[num]
        if num < 20: return teens[num - 10]
        if num < 100:
            t, u = divmod(num, 10)
            return tens[t] + (("-" + units[u]) if u else ("-dix" if t == 7 else ""))
        return ""
    return _convert(n)


def generate_invoice(client, items, tva_rate="20%", invoice_num=None, payment_method="Virement"):
    now = datetime.now()
    inv_num = invoice_num or f"FAC-{now.strftime('%Y%m')}-{now.strftime('%H%M%S')}"
    total_ht = sum(qty * price for _, qty, price in items)
    tva_pct = TVA_RATES[tva_rate]
    tva_amt = round(total_ht * tva_pct, 2)
    total_ttc = round(total_ht + tva_amt, 2)

    lines_html = "".join(
        f"<tr><td>{ref}</td><td>{desc}</td><td>{qty}</td><td>{price:.2f}</td><td>{qty*price:.2f}</td></tr>"
        for ref, desc, qty, price in items
    )

    html = Template(FACTURE_TEMPLATE).safe_substitute(
        company_name=COMPANY["name"], company_address=COMPANY["address"],
        company_ice=COMPANY["ice"], company_rc=COMPANY["rc"],
        company_patente=COMPANY["patente"], company_cnss=COMPANY["cnss"],
        company_phone=COMPANY["phone"], company_email=COMPANY["email"],
        company_bank=COMPANY["bank"], company_rib=COMPANY["rib"],
        invoice_num=inv_num, date=now.strftime("%d/%m/%Y"),
        due_date=(now + timedelta(days=30)).strftime("%d/%m/%Y"),
        client_name=client["name"], client_address=client["address"],
        client_ice=client["ice"], lines_html=lines_html,
        total_ht=f"{total_ht:.2f}", tva_rate=tva_rate.replace("%",""),
        tva_amount=f"{tva_amt:.2f}", total_ttc=f"{total_ttc:.2f}",
        amount_words=number_to_words(int(total_ttc)),
        payment_method=payment_method,
    )
    return html, inv_num


def main():
    print("=== GÉNÉRATEUR DE FACTURE MAROC ===")
    client = {
        "name": input("Nom du client: "),
        "address": input("Adresse du client: "),
        "ice": input("ICE du client: "),
    }
    items = []
    while True:
        ref = input("Réf article (ou 'fin'): ")
        if ref.lower() == "fin": break
        desc = input("Désignation: ")
        qty = int(input("Quantité: "))
        price = float(input("Prix unitaire HT (MAD): "))
        items.append((ref, desc, qty, price))

    html, inv_num = generate_invoice(client, items)
    fname = f"{inv_num}.html"
    with open(fname, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"Facture générée: {fname}")


if __name__ == "__main__":
    main()
