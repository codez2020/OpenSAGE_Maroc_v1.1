"""Test OpenSAGE Maroc initialization."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from core.database import init_database, get_connection

init_database()
conn = get_connection()

counts = [
    ("Plan comptable", conn.execute("SELECT COUNT(*) FROM plan_comptable").fetchone()[0]),
    ("Clients", conn.execute("SELECT COUNT(*) FROM clients").fetchone()[0]),
    ("Fournisseurs", conn.execute("SELECT COUNT(*) FROM fournisseurs").fetchone()[0]),
    ("Documents", conn.execute("SELECT COUNT(*) FROM documents").fetchone()[0]),
    ("Exercices", conn.execute("SELECT COUNT(*) FROM exercices").fetchone()[0]),
    ("Société", conn.execute("SELECT COUNT(*) FROM company").fetchone()[0]),
]
conn.close()

for name, count in counts:
    print(f"  {name:15s}: {count}")
print("\n>> Base de donnees initialisee avec succes")

# Try importing main app
print("\nTest d'import des modules...")
from core.config import *
print(">> Configuration chargee")
print(">> OpenSAGE Maroc pret a etre lance")
