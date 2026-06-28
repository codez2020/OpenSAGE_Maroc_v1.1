"""
Calculateur IS (Impôt sur les Sociétés) – Maroc 2026
Calcule l'IS, les acomptes provisionnels, la cotisation minimale.
"""

def calculer_is(resultat_fiscal):
    """Calcule l'IS selon le barème marocain 2026."""
    if resultat_fiscal <= 100000:
        taux = 0.10
    elif resultat_fiscal <= 1000000:
        taux = 0.20
    else:
        taux = 0.31
    is_brut = resultat_fiscal * taux
    return is_brut, taux


def cotisation_minimale(ca_ht, type_activite="services"):
    """Calcule la cotisation minimale (0.5% du CA)."""
    taux_cm = 0.005
    cm = ca_ht * taux_cm
    seuil_min = 3000
    return max(cm, seuil_min)


def acomptes(is_annuel):
    """4 acomptes provisionnels de 25% chacun."""
    acompte = is_annuel / 4
    echeances = ["31/03", "30/06", "30/09", "31/12"]
    print("Acomptes provisionnels:")
    for i, ech in enumerate(echeances):
        print(f"  Acompte {i+1}: {acompte:.2f} MAD avant le {ech}")


def main():
    print("=== CALCULATEUR IS MAROC 2026 ===\n")
    try:
        resultat = float(input("Résultat fiscal (bénéfice net en MAD): "))
        ca = float(input("Chiffre d'affaires HT (MAD): "))

        is_brut, taux = calculer_is(resultat)
        cm = cotisation_minimale(ca)

        print(f"\nTaux applicable: {taux*100:.0f}%")
        print(f"IS brut: {is_brut:,.2f} MAD")
        print(f"Cotisation minimale (0.5% du CA): {cm:,.2f} MAD")

        is_a_payer = max(is_brut, cm)
        print(f"IS à payer: {is_a_payer:,.2f} MAD")

        acomptes(is_a_payer)

        print(f"\nDate limite de déclaration: 31 mars N+1")
    except ValueError:
        print("Erreur: saisissez des nombres valides.")


if __name__ == "__main__":
    main()
