"""
OpenSAGE Maroc - Configuration
Taux, parametres, constantes pour la comptabilite marocaine 2026
"""

# TVA Rates
TVA_RATES = [
    ("20%", 0.20, "Normal"),
    ("14%", 0.14, "Intermediaire"),
    ("10%", 0.10, "Reduit"),
    ("8%", 0.08, "Specifique"),
    ("0%", 0.00, "Exonere"),
]

# IS Rates
IS_RATES = [
    (0, 100000, 0.10),
    (100001, 1000000, 0.20),
    (1000001, float("inf"), 0.31),
]

# IR Bareme
IR_BAREME = [
    (0, 30000, 0, 0),
    (30001, 50000, 0.10, 3000),
    (50001, 60000, 0.20, 8000),
    (60001, 80000, 0.30, 14000),
    (80001, 180000, 0.34, 17200),
    (180001, float("inf"), 0.38, 24400),
]

# CNSS
CNSS_SALARIAL = 0.0674
CNSS_PATRONAL = 0.1309
CNSS_PLAFOND = 6000
AMO_PLAFOND = 18000

# Accounting periods
MONTHS_FR = [
    "Janvier", "Fevrier", "Mars", "Avril", "Mai", "Juin",
    "Juillet", "Aout", "Septembre", "Octobre", "Novembre", "Decembre"
]

APP_NAME = "OpenSAGE Maroc - Comptabilite"
APP_VERSION = "1.0.0"
