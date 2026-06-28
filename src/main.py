"""
OpenSAGE Maroc - Application de Comptabilite
Interface graphique professionnelle pour la gestion comptable
Conforme CGNC Maroc - 2026
"""

import os
import sys
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from datetime import datetime, date
from decimal import Decimal

# Add parent to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    import ttkbootstrap as tb
    from ttkbootstrap.constants import *
    from ttkbootstrap.tableview import Tableview
    from ttkbootstrap.dialogs import Messagebox, Querybox
except ImportError:
    import tkinter.messagebox as mb
    Messagebox = mb
    # Fallback to regular tkinter if ttkbootstrap not available
    tb = None

from core.database import init_database, get_connection, DB_PATH
from core.config import *

# App directories
APP_DIR = os.path.dirname(os.path.abspath(__file__))


def format_mad(amount):
    """Format amount in MAD."""
    if amount is None:
        return "0,00"
    return f"{amount:,.2f}"


class OpenSageMarocApp:
    def __init__(self):
        # Initialize database
        init_database()

        # Create main window
        if tb:
            self.root = tb.Window(title=APP_NAME, themename="superhero", size=(1400, 850))
        else:
            self.root = tk.Tk()
            self.root.title(APP_NAME)
            self.root.geometry("1400x850")

        self.root.minsize(1200, 700)

        # Build UI
        self._build_menu()
        self._build_sidebar()
        self._build_main_area()

        # Load company name
        self._load_company_info()

        # Center window
        self._center_window()

    def _center_window(self):
        self.root.update_idletasks()
        w = self.root.winfo_width()
        h = self.root.winfo_height()
        sw = self.root.winfo_screenwidth()
        sh = self.root.winfo_screenheight()
        x = (sw - w) // 2
        y = (sh - h) // 2
        self.root.geometry(f"+{x}+{y}")

    def _build_menu(self):
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)

        # File menu
        file_menu = tk.Menu(menubar, tearoff=0)
        file_menu.add_command(label="Paramètres société", command=self.show_settings)
        file_menu.add_command(label="Changer exercice", command=self.show_exercice)
        file_menu.add_separator()
        file_menu.add_command(label="Sauvegarder base", command=self.backup_database)
        file_menu.add_command(label="Restaurer base", command=self.restore_database)
        file_menu.add_separator()
        file_menu.add_command(label="Quitter", command=self.root.quit)
        menubar.add_cascade(label="Fichier", menu=file_menu)

        # Tools menu
        tools_menu = tk.Menu(menubar, tearoff=0)
        tools_menu.add_command(label="Calculatrice", command=self._open_calculator)
        tools_menu.add_command(label="Générer PDF fillables", command=self._generate_pdfs)
        menubar.add_cascade(label="Outils", menu=tools_menu)

        # Help menu
        help_menu = tk.Menu(menubar, tearoff=0)
        help_menu.add_command(label="Manuel comptable", command=self._open_manual)
        help_menu.add_command(label="À propos", command=self._show_about)
        menubar.add_cascade(label="Aide", menu=help_menu)

    def _build_sidebar(self):
        """Build left sidebar with navigation buttons."""
        sidebar = tk.Frame(self.root, width=200, bg="#2c3e50")
        sidebar.pack(side=tk.LEFT, fill=tk.Y)
        sidebar.pack_propagate(False)

        # App title in sidebar
        title_frame = tk.Frame(sidebar, bg="#1a252f", height=70)
        title_frame.pack(fill=tk.X)
        title_frame.pack_propagate(False)
        tk.Label(title_frame, text="OpenSAGE Maroc", fg="white", bg="#1a252f",
                 font=("Arial", 14, "bold")).pack(expand=True)
        tk.Label(title_frame, text="Comptabilité", fg="#3498db", bg="#1a252f",
                 font=("Arial", 9)).pack()

        # Navigation buttons
        self.nav_btns = {}
        nav_items = [
            ("🏠", "Tableau de bord", self.show_dashboard),
            ("👥", "Clients", self.show_clients),
            ("🏭", "Fournisseurs", self.show_fournisseurs),
            ("📄", "Factures", self.show_factures),
            ("📋", "Devis", self.show_devis),
            ("🏦", "Banque", self.show_banque),
            ("💰", "TVA", self.show_tva),
            ("👷", "Paie", self.show_paie),
            ("📊", "Plan comptable", self.show_plan_comptable),
            ("📈", "Rapports", self.show_rapports),
            ("⚙️", "Paramètres", self.show_settings),
        ]

        btn_frame = tk.Frame(sidebar, bg="#2c3e50")
        btn_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=10)

        for icon, text, command in nav_items:
            btn = tk.Button(btn_frame, text=f"  {icon} {text}", anchor="w",
                            bg="#34495e", fg="white", bd=0, height=2,
                            font=("Arial", 10),
                            activebackground="#3498db", activeforeground="white",
                            cursor="hand2", command=command)
            btn.pack(fill=tk.X, pady=1)
            self.nav_btns[text] = btn

        # Version
        ver_frame = tk.Frame(sidebar, bg="#2c3e50")
        ver_frame.pack(side=tk.BOTTOM, fill=tk.X, pady=5)
        tk.Label(ver_frame, text=f"v{APP_VERSION}", fg="#7f8c8d",
                 bg="#2c3e50", font=("Arial", 8)).pack()

    def _build_main_area(self):
        """Build main content area with notebook tabs."""
        self.main_frame = tk.Frame(self.root, bg="white")
        self.main_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        if tb:
            style = "primary"
        else:
            style = None

        self.notebook = ttk.Notebook(self.main_frame)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        # Initialize all pages
        self.pages = {}
        self._init_dashboard()
        self._init_clients()
        self._init_fournisseurs()
        self._init_factures()
        self._init_devis()
        self._init_banque()
        self._init_tva()
        self._init_paie()
        self._init_plan_comptable()
        self._init_rapports()
        self._init_settings()

        # Hide notebook tabs (use sidebar instead)
        self.notebook.hide(0)  # Will manage tabs via sidebar

    def _add_page(self, title, frame):
        """Add a page to the notebook."""
        self.pages[title] = frame
        self.notebook.add(frame, text=title)

    def _switch_page(self, title):
        """Switch to a specific page."""
        if title in self.pages:
            for i in range(self.notebook.index("end")):
                if self.notebook.tab(i, "text") == title:
                    self.notebook.select(i)
                    break

    def _load_company_info(self):
        """Load company name in title."""
        conn = get_connection()
        c = conn.cursor()
        row = c.execute("SELECT name FROM company WHERE id=1").fetchone()
        conn.close()
        if row:
            self.root.title(f"{APP_NAME} - {row['name']}")

    # ─── DASHBOARD ───────────────────────────────────
    def _init_dashboard(self):
        frame = tk.Frame(self.notebook, bg="white")
        self._add_page("Tableau de bord", frame)

        # KPI cards
        card_frame = tk.Frame(frame, bg="white")
        card_frame.pack(fill=tk.X, padx=20, pady=20)

        self.kpi_labels = {}
        kpis = [
            ("CA Mensuel", "0,00 MAD", "#1a73e8"),
            ("TVA à payer", "0,00 MAD", "#dc3545"),
            ("Créances", "0,00 MAD", "#ffc107"),
            ("Trésorerie", "0,00 MAD", "#28a745"),
        ]
        for i, (title, value, color) in enumerate(kpis):
            card = tk.Frame(card_frame, bg=color, relief=tk.RAISED, bd=1)
            card.grid(row=0, column=i, padx=10, sticky="nsew")
            card_frame.grid_columnconfigure(i, weight=1)
            tk.Label(card, text=title, fg="white", bg=color,
                     font=("Arial", 9)).pack(pady=(10, 0))
            lbl = tk.Label(card, text=value, fg="white", bg=color,
                           font=("Arial", 18, "bold"))
            lbl.pack(pady=(5, 10))
            self.kpi_labels[title] = lbl

        # Quick actions
        actions_frame = tk.LabelFrame(frame, text="Actions rapides", bg="white",
                                       font=("Arial", 10, "bold"))
        actions_frame.pack(fill=tk.X, padx=20, pady=10)

        actions = [
            ("➕ Nouveau client", self.show_clients),
            ("📄 Nouvelle facture", self.show_factures),
            ("💰 Déclaration TVA", self.show_tva),
            ("📊 Rapport mensuel", self.show_rapports),
        ]
        for i, (text, cmd) in enumerate(actions):
            btn = tk.Button(actions_frame, text=text, command=cmd,
                           bg="#f8f9fa", relief=tk.RAISED, padx=15, pady=5)
            btn.grid(row=0, column=i, padx=5, pady=10)

        # Recent activity
        recent_frame = tk.LabelFrame(frame, text="Dernières activités", bg="white",
                                      font=("Arial", 10, "bold"))
        recent_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)

        self.recent_tree = ttk.Treeview(recent_frame,
                                         columns=("Date", "Type", "Réf", "Client", "Montant"),
                                         show="headings", height=8)
        for col, w in [("Date", 100), ("Type", 100), ("Réf", 120), ("Client", 200), ("Montant", 120)]:
            self.recent_tree.heading(col, text=col)
            self.recent_tree.column(col, width=w)
        self.recent_tree.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        self._refresh_dashboard()

    def _refresh_dashboard(self):
        conn = get_connection()
        c = conn.cursor()

        # CA Mensuel (current month)
        m = datetime.now().month
        y = datetime.now().year
        row = c.execute("""
            SELECT COALESCE(SUM(total_ht), 0) FROM documents
            WHERE doc_type='Facture' AND status='Validé'
            AND strftime('%m', doc_date)=printf('%02d', ?) AND strftime('%Y', doc_date)=?
        """, (m, str(y))).fetchone()
        if row and "CA Mensuel" in self.kpi_labels:
            self.kpi_labels["CA Mensuel"].config(text=f"{row[0]:,.2f} MAD")

        # TVA
        row = c.execute("""
            SELECT COALESCE(SUM(total_tva), 0) FROM documents
            WHERE doc_type='Facture' AND status='Validé'
        """).fetchone()
        if row and "TVA à payer" in self.kpi_labels:
            self.kpi_labels["TVA à payer"].config(text=f"{row[0]:,.2f} MAD")

        # Recent docs
        for item in self.recent_tree.get_children():
            self.recent_tree.delete(item)
        rows = c.execute("""
            SELECT doc_date, doc_type, doc_number,
                COALESCE((SELECT name FROM clients WHERE id=documents.client_id), ''),
                total_ttc FROM documents
            ORDER BY created_at DESC LIMIT 20
        """).fetchall()
        for r in rows:
            self.recent_tree.insert("", tk.END, values=r)
        conn.close()

    # ─── CLIENTS ─────────────────────────────────────
    def _init_clients(self):
        frame = tk.Frame(self.notebook, bg="white")
        self._add_page("Clients", frame)

        # Toolbar
        toolbar = tk.Frame(frame, bg="white")
        toolbar.pack(fill=tk.X, padx=10, pady=5)
        tk.Button(toolbar, text="➕ Nouveau client", command=self._add_client,
                 bg="#28a745", fg="white", padx=10).pack(side=tk.LEFT, padx=2)
        tk.Button(toolbar, text="✏️ Modifier", command=self._edit_client,
                 bg="#ffc107", padx=10).pack(side=tk.LEFT, padx=2)
        tk.Button(toolbar, text="🗑️ Supprimer", command=self._delete_client,
                 bg="#dc3545", fg="white", padx=10).pack(side=tk.LEFT, padx=2)
        tk.Button(toolbar, text="🔄 Actualiser", command=self._refresh_clients,
                 bg="#17a2b8", fg="white", padx=10).pack(side=tk.LEFT, padx=2)

        # Search
        tk.Label(toolbar, text="Rechercher:", bg="white").pack(side=tk.RIGHT, padx=2)
        self.client_search = tk.Entry(toolbar, width=25)
        self.client_search.pack(side=tk.RIGHT, padx=2)
        self.client_search.bind("<KeyRelease>", lambda e: self._refresh_clients())

        # Treeview
        cols = ("Code", "Nom", "ICE", "RC", "Ville", "Tél", "Créances")
        self.clients_tree = ttk.Treeview(frame, columns=cols, show="headings", height=20)
        for col, w in zip(cols, [100, 200, 130, 100, 120, 120, 120]):
            self.clients_tree.heading(col, text=col)
            self.clients_tree.column(col, width=w)
        self.clients_tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        self._refresh_clients()

    def _refresh_clients(self):
        for item in self.clients_tree.get_children():
            self.clients_tree.delete(item)
        conn = get_connection()
        search = self.client_search.get().strip() if hasattr(self, 'client_search') else ""
        rows = conn.execute("""
            SELECT c.code, c.name, c.ice, c.rc, c.city, c.phone,
                COALESCE((SELECT SUM(total_ttc) FROM documents WHERE client_id=c.id AND status='Validé' AND doc_type='Facture'), 0)
            FROM clients c WHERE c.is_active=1
            AND (?='' OR c.name LIKE ? OR c.ice LIKE ? OR c.code LIKE ?)
            ORDER BY c.name
        """, (search, f"%{search}%", f"%{search}%", f"%{search}%")).fetchall()
        for r in rows:
            self.clients_tree.insert("", tk.END, values=r)
        conn.close()

    def _add_client(self):
        self._client_form("Ajouter un client")

    def _edit_client(self):
        sel = self.clients_tree.selection()
        if not sel:
            Messagebox.show_warning("Veuillez sélectionner un client.", "Attention")
            return
        client_code = self.clients_tree.item(sel[0])["values"][0]
        self._client_form("Modifier le client", client_code)

    def _client_form(self, title, code=None):
        win = tk.Toplevel(self.root)
        win.title(title)
        win.geometry("700x600")
        win.transient(self.root)
        win.grab_set()

        conn = get_connection()
        data = {}
        if code:
            row = conn.execute("SELECT * FROM clients WHERE code=?", (code,)).fetchone()
            if row:
                data = dict(row)

        main = tk.Frame(win, padx=20, pady=20)
        main.pack(fill=tk.BOTH, expand=True)

        fields = []
        entries = {}
        row_idx = 0
        for label, key, width in [
            ("Code", "code", 15), ("Raison sociale", "name", 40),
            ("ICE", "ice", 20), ("RC", "rc", 20),
            ("IF Fiscal", "if_fiscal", 20), ("Patente", "patente", 20),
            ("Adresse", "address", 40), ("Ville", "city", 20),
            ("Téléphone", "phone", 20), ("Email", "email", 30),
            ("Contact", "contact_name", 30), ("Délai paiement", "payment_terms", 15),
            ("Limite crédit (MAD)", "credit_limit", 15), ("TVA (%)", "tva_rate", 10),
        ]:
            tk.Label(main, text=label).grid(row=row_idx, column=0, sticky="w", pady=2)
            ent = tk.Entry(main, width=width)
            ent.grid(row=row_idx, column=1, sticky="ew", padx=(5, 20), pady=2)
            if key in data:
                ent.insert(0, str(data[key] or ""))
            entries[key] = ent
            row_idx += 1

        def save():
            vals = {k: e.get().strip() for k, e in entries.items()}
            if not vals.get("name"):
                Messagebox.show_warning("Le nom du client est obligatoire.", "Erreur")
                return
            if code:
                q = "UPDATE clients SET name=?, ice=?, rc=?, if_fiscal=?, patente=?, address=?, city=?, phone=?, email=?, contact_name=?, payment_terms=?, credit_limit=?, tva_rate=? WHERE code=?"
                conn.execute(q, (vals["name"], vals["ice"], vals["rc"], vals["if_fiscal"],
                    vals["patente"], vals["address"], vals["city"], vals["phone"],
                    vals["email"], vals["contact_name"], vals["payment_terms"],
                    float(vals["credit_limit"]) if vals["credit_limit"] else 0,
                    vals["tva_rate"], code))
            else:
                if not vals["code"]:
                    vals["code"] = f"C{datetime.now().strftime('%y%m%d%H%M%S')}"
                q = """INSERT INTO clients (code, name, ice, rc, if_fiscal, patente, address, city,
                    phone, email, contact_name, payment_terms, credit_limit, tva_rate)
                    VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)"""
                conn.execute(q, (vals["code"], vals["name"], vals["ice"], vals["rc"],
                    vals["if_fiscal"], vals["patente"], vals["address"], vals["city"],
                    vals["phone"], vals["email"], vals["contact_name"], vals["payment_terms"],
                    float(vals["credit_limit"]) if vals["credit_limit"] else 0, vals["tva_rate"]))
            conn.commit()
            conn.close()
            win.destroy()
            self._refresh_clients()
            Messagebox.show_info("Client enregistré avec succès.", "Succès")

        tk.Button(main, text="💾 Enregistrer", command=save,
                 bg="#28a745", fg="white", padx=20, pady=5).grid(row=row_idx, column=0, columnspan=2, pady=20)

    def _delete_client(self):
        sel = self.clients_tree.selection()
        if not sel:
            return
        code = self.clients_tree.item(sel[0])["values"][0]
        if Messagebox.show_question("Supprimer ce client ?", "Confirmation"):
            conn = get_connection()
            conn.execute("UPDATE clients SET is_active=0 WHERE code=?", (code,))
            conn.commit()
            conn.close()
            self._refresh_clients()

    # ─── FOURNISSEURS ────────────────────────────────
    def _init_fournisseurs(self):
        frame = tk.Frame(self.notebook, bg="white")
        self._add_page("Fournisseurs", frame)

        toolbar = tk.Frame(frame, bg="white")
        toolbar.pack(fill=tk.X, padx=10, pady=5)
        tk.Button(toolbar, text="➕ Nouveau fournisseur", command=self._add_fournisseur,
                 bg="#28a745", fg="white", padx=10).pack(side=tk.LEFT, padx=2)
        tk.Button(toolbar, text="🔄 Actualiser", command=self._refresh_fournisseurs,
                 bg="#17a2b8", fg="white", padx=10).pack(side=tk.LEFT, padx=2)

        cols = ("Code", "Nom", "ICE", "RC", "Ville", "Tél")
        self.four_tree = ttk.Treeview(frame, columns=cols, show="headings", height=20)
        for col, w in zip(cols, [100, 200, 130, 100, 120, 120]):
            self.four_tree.heading(col, text=col)
            self.four_tree.column(col, width=w)
        self.four_tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        self._refresh_fournisseurs()

    def _refresh_fournisseurs(self):
        for item in self.four_tree.get_children():
            self.four_tree.delete(item)
        conn = get_connection()
        rows = conn.execute(
            "SELECT code, name, ice, rc, city, phone FROM fournisseurs WHERE is_active=1 ORDER BY name"
        ).fetchall()
        for r in rows:
            self.four_tree.insert("", tk.END, values=r)
        conn.close()

    def _add_fournisseur(self):
        win = tk.Toplevel(self.root)
        win.title("Ajouter fournisseur")
        win.geometry("600x500")
        win.transient(self.root)
        win.grab_set()

        main = tk.Frame(win, padx=20, pady=20)
        main.pack(fill=tk.BOTH, expand=True)

        entries = {}
        fields = [
            ("Raison sociale", "name", 40),
            ("ICE", "ice", 20), ("RC", "rc", 20),
            ("Adresse", "address", 40), ("Ville", "city", 20),
            ("Téléphone", "phone", 20), ("Email", "email", 30),
        ]
        for i, (label, key, w) in enumerate(fields):
            tk.Label(main, text=label).grid(row=i, column=0, sticky="w", pady=2)
            e = tk.Entry(main, width=w)
            e.grid(row=i, column=1, sticky="ew", padx=5, pady=2)
            entries[key] = e

        def save():
            conn = get_connection()
            code = f"F{datetime.now().strftime('%y%m%d%H%M%S')}"
            vals = {k: e.get().strip() for k, e in entries.items()}
            conn.execute("""INSERT INTO fournisseurs (code, name, ice, rc, address, city, phone, email)
                VALUES (?,?,?,?,?,?,?,?)""",
                (code, vals["name"], vals["ice"], vals["rc"], vals["address"],
                 vals["city"], vals["phone"], vals["email"]))
            conn.commit()
            conn.close()
            win.destroy()
            self._refresh_fournisseurs()

        tk.Button(main, text="Enregistrer", command=save,
                 bg="#28a745", fg="white", padx=20, pady=5).grid(row=len(fields), column=0, columnspan=2, pady=20)

    # ─── FACTURES ────────────────────────────────────
    def _init_factures(self):
        frame = tk.Frame(self.notebook, bg="white")
        self._add_page("Factures", frame)

        toolbar = tk.Frame(frame, bg="white")
        toolbar.pack(fill=tk.X, padx=10, pady=5)
        tk.Button(toolbar, text="➕ Nouvelle facture", command=self._add_facture,
                 bg="#28a745", fg="white", padx=10).pack(side=tk.LEFT, padx=2)
        tk.Button(toolbar, text="🔍 Détails", command=self._view_facture,
                 bg="#3498db", fg="white", padx=10).pack(side=tk.LEFT, padx=2)
        tk.Button(toolbar, text="🔄 Actualiser", command=self._refresh_factures,
                 bg="#17a2b8", fg="white", padx=10).pack(side=tk.LEFT, padx=2)

        cols = ("N°", "Date", "Client", "Montant HT", "TVA", "TTC", "Statut")
        self.fact_tree = ttk.Treeview(frame, columns=cols, show="headings", height=20)
        col_widths = [130, 100, 200, 120, 100, 120, 100]
        for col, w in zip(cols, col_widths):
            self.fact_tree.heading(col, text=col)
            self.fact_tree.column(col, width=w)
        self.fact_tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        self._refresh_factures()

    def _refresh_factures(self):
        for item in self.fact_tree.get_children():
            self.fact_tree.delete(item)
        conn = get_connection()
        rows = conn.execute("""
            SELECT d.doc_number, d.doc_date,
                COALESCE((SELECT name FROM clients WHERE id=d.client_id), '-'),
                d.total_ht, d.total_tva, d.total_ttc, d.status
            FROM documents d WHERE d.doc_type='Facture'
            ORDER BY d.created_at DESC LIMIT 100
        """).fetchall()
        for r in rows:
            tags = ()
            if r[6] == "Validé":
                tags = ("success",)
            elif r[6] == "Brouillon":
                tags = ("warning",)
            self.fact_tree.insert("", tk.END, values=r, tags=tags)
        conn.close()

    def _add_facture(self):
        win = tk.Toplevel(self.root)
        win.title("Nouvelle facture")
        win.geometry("900x700")
        win.transient(self.root)
        win.grab_set()

        main = tk.Frame(win, padx=20, pady=10)
        main.pack(fill=tk.BOTH, expand=True)

        # Header
        hdr = tk.Frame(main)
        hdr.pack(fill=tk.X)
        tk.Label(hdr, text="Facture N:").pack(side=tk.LEFT)
        num_ent = tk.Entry(hdr, width=20)
        num_ent.insert(0, f"FAC-{datetime.now().strftime('%Y%m%d-%H%M%S')}")
        num_ent.pack(side=tk.LEFT, padx=5)
        tk.Label(hdr, text="Date:").pack(side=tk.LEFT, padx=(20, 0))
        date_ent = tk.Entry(hdr, width=15)
        date_ent.insert(0, datetime.now().strftime("%d/%m/%Y"))
        date_ent.pack(side=tk.LEFT, padx=5)

        # Client selection
        tk.Label(main, text="Client:", font=("Arial", 10, "bold")).pack(anchor="w", pady=(10, 0))
        client_frame = tk.Frame(main)
        client_frame.pack(fill=tk.X)
        self._fact_client_combo = ttk.Combobox(client_frame, width=50)
        self._fact_client_combo.pack(side=tk.LEFT)
        conn = get_connection()
        clients = conn.execute("SELECT id, name, ice FROM clients WHERE is_active=1 ORDER BY name").fetchall()
        self._fact_clients = clients
        self._fact_client_combo["values"] = [f"{c['name']} ({c['ice'] or 'N/A'})" for c in clients]
        conn.close()

        # Lines table
        tk.Label(main, text="Lignes de facture:", font=("Arial", 10, "bold")).pack(anchor="w", pady=(10, 0))
        lines_frame = tk.Frame(main)
        lines_frame.pack(fill=tk.BOTH, expand=True)

        cols = ("Réf", "Description", "Qté", "PU HT", "TVA", "Total HT")
        self._fact_lines_tree = ttk.Treeview(lines_frame, columns=cols, show="headings", height=8)
        for col, w in zip(cols, [100, 250, 60, 100, 60, 120]):
            self._fact_lines_tree.heading(col, text=col)
            self._fact_lines_tree.column(col, width=w)
        self._fact_lines_tree.pack(fill=tk.BOTH, expand=True, pady=5)

        # Add line button
        tk.Button(lines_frame, text="➕ Ajouter ligne", command=lambda: self._add_facture_line(
            self._fact_lines_tree, self._update_fact_totals),
            bg="#3498db", fg="white").pack(anchor="w", pady=2)

        # Totals
        tot_frame = tk.Frame(main)
        tot_frame.pack(fill=tk.X, pady=10)
        self._fact_total_ht = tk.Label(tot_frame, text="Total HT: 0,00 MAD",
                                       font=("Arial", 10, "bold"))
        self._fact_total_ht.pack(anchor="e")
        self._fact_total_tva = tk.Label(tot_frame, text="TVA: 0,00 MAD")
        self._fact_total_tva.pack(anchor="e")
        self._fact_total_ttc = tk.Label(tot_frame, text="TOTAL TTC: 0,00 MAD",
                                        font=("Arial", 12, "bold"), fg="#dc3545")
        self._fact_total_ttc.pack(anchor="e")

        # Buttons
        btn_frame = tk.Frame(main)
        btn_frame.pack(fill=tk.X, pady=10)

        def save(validate=False):
            num = num_ent.get()
            date_val = date_ent.get()
            sel = self._fact_client_combo.current()
            if sel < 0:
                Messagebox.show_warning("Sélectionnez un client.", "Erreur")
                return
            client_id = self._fact_clients[sel]["id"]

            if not self._fact_lines_tree.get_children():
                Messagebox.show_warning("Ajoutez au moins une ligne.", "Erreur")
                return

            lines = []
            for item in self._fact_lines_tree.get_children():
                vals = self._fact_lines_tree.item(item)["values"]
                lines.append(vals)

            total_ht = sum(float(l[5].replace(",", "")) for l in lines if l[5])
            tva_rate = "20%"
            tva_amount = 0
            for l in lines:
                try:
                    rate = float(l[4].replace("%", "")) / 100
                    ht = float(l[5].replace(",", ""))
                    tva_amount += ht * rate
                except:
                    pass
            total_ttc = total_ht + tva_amount

            conn = get_connection()
            doc_id = conn.execute(
                "INSERT INTO documents (doc_type, doc_number, doc_date, client_id, total_ht, total_tva, total_ttc, tva_rate, status) VALUES (?,?,?,?,?,?,?,?,?)",
                ("Facture", num, date_val, client_id, total_ht, tva_amount, total_ttc, tva_rate, "Validé" if validate else "Brouillon")
            ).lastrowid

            for i, l in enumerate(lines):
                try:
                    qty = float(l[2]) if l[2] else 1
                    pu = float(l[3].replace(",", "")) if l[3] else 0
                    tva_r = l[4] if l[4] else "20%"
                    line_ht = qty * pu
                    conn.execute(
                        "INSERT INTO document_lines (doc_id, line_num, reference, description, quantity, unit_price, tva_rate, total_ht) VALUES (?,?,?,?,?,?,?,?)",
                        (doc_id, i + 1, l[0], l[1], qty, pu, tva_r, line_ht)
                    )
                except:
                    pass
            conn.commit()
            conn.close()
            win.destroy()
            self._refresh_factures()
            self._refresh_dashboard()
            Messagebox.show_info(f"Facture {num} enregistrée.", "Succès")

        tk.Button(btn_frame, text="💾 Enregistrer (Brouillon)", command=save,
                 bg="#ffc107", padx=15, pady=5).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="✅ Valider et enregistrer", command=lambda: save(True),
                 bg="#28a745", fg="white", padx=15, pady=5).pack(side=tk.LEFT, padx=5)

    def _add_facture_line(self, tree, update_callback):
        win = tk.Toplevel(self.root)
        win.title("Ajouter ligne")
        win.geometry("500x250")
        win.transient(self.root)
        win.grab_set()

        fields = {}
        for i, (label, key) in enumerate([
            ("Référence", "ref"), ("Description", "desc"),
            ("Quantité", "qty"), ("Prix unitaire HT", "pu"),
            ("TVA (%)", "tva"),
        ]):
            tk.Label(win, text=label).grid(row=i, column=0, padx=10, pady=5, sticky="w")
            e = tk.Entry(win, width=40)
            e.grid(row=i, column=1, padx=10, pady=5)
            if key == "qty":
                e.insert(0, "1")
            elif key == "tva":
                e.insert(0, "20%")
            fields[key] = e

        def add():
            ref = fields["ref"].get()
            desc = fields["desc"].get()
            try:
                qty = float(fields["qty"].get())
                pu = float(fields["pu"].get().replace(",", ""))
            except:
                Messagebox.show_warning("Vérifiez les valeurs numériques.", "Erreur")
                return
            tva = fields["tva"].get() or "20%"
            total_ht = qty * pu
            tree.insert("", tk.END, values=(ref, desc, qty, f"{pu:,.2f}", tva, f"{total_ht:,.2f}"))
            update_callback()
            win.destroy()

        tk.Button(win, text="Ajouter", command=add,
                 bg="#28a745", fg="white", padx=20).grid(row=5, column=0, columnspan=2, pady=20)

    def _update_fact_totals(self):
        total_ht = 0
        total_tva = 0
        for item in self._fact_lines_tree.get_children():
            vals = self._fact_lines_tree.item(item)["values"]
            try:
                ht = float(vals[5].replace(",", ""))
                rate = float(vals[4].replace("%", "")) / 100
                total_ht += ht
                total_tva += ht * rate
            except:
                pass
        total_ttc = total_ht + total_tva
        self._fact_total_ht.config(text=f"Total HT: {total_ht:,.2f} MAD")
        self._fact_total_tva.config(text=f"TVA: {total_tva:,.2f} MAD")
        self._fact_total_ttc.config(text=f"TOTAL TTC: {total_ttc:,.2f} MAD")

    def _view_facture(self):
        sel = self.fact_tree.selection()
        if not sel:
            return
        vals = self.fact_tree.item(sel[0])["values"]
        num = vals[0]
        conn = get_connection()
        doc = conn.execute("SELECT * FROM documents WHERE doc_number=?", (num,)).fetchone()
        lines = conn.execute("SELECT * FROM document_lines WHERE doc_id=?", (doc["id"],)).fetchall()
        conn.close()

        if not doc:
            return

        win = tk.Toplevel(self.root)
        win.title(f"Facture {num}")
        win.geometry("700x500")
        win.transient(self.root)

        main = tk.Frame(win, padx=20, pady=10)
        main.pack(fill=tk.BOTH, expand=True)

        info_text = f"""Facture N: {doc['doc_number']}
Date: {doc['doc_date']}  |  Échéance: {doc['due_date'] or 'N/A'}
Client: {doc['client_id']}
Statut: {doc['status']}
"""
        tk.Label(main, text=info_text, justify=tk.LEFT, font=("Arial", 10)).pack(anchor="w")

        tk.Label(main, text="Lignes:", font=("Arial", 10, "bold")).pack(anchor="w", pady=(10, 0))
        tree = ttk.Treeview(main, columns=("Réf", "Description", "Qté", "PU", "Total"),
                           show="headings", height=6)
        for col, w in zip(["Réf", "Description", "Qté", "PU", "Total"], [100, 250, 60, 100, 100]):
            tree.heading(col, text=col)
            tree.column(col, width=w)
        for l in lines:
            tree.insert("", tk.END, values=(l["reference"], l["description"],
                                            l["quantity"], f"{l['unit_price']:,.2f}", f"{l['total_ht']:,.2f}"))
        tree.pack(fill=tk.BOTH, expand=True, pady=5)

        tot = f"\nTotal HT: {doc['total_ht']:,.2f} MAD\nTVA: {doc['total_tva']:,.2f} MAD\nTOTAL TTC: {doc['total_ttc']:,.2f} MAD"
        tk.Label(main, text=tot, font=("Arial", 11, "bold"), justify=tk.RIGHT).pack(anchor="e")

    # ─── DEVIS ───────────────────────────────────────
    def _init_devis(self):
        frame = tk.Frame(self.notebook, bg="white")
        self._add_page("Devis", frame)
        tk.Label(frame, text="Gestion des devis", font=("Arial", 14, "bold"),
                bg="white").pack(pady=10)
        cols = ("N°", "Date", "Client", "Total TTC", "Validité", "Statut")
        tree = ttk.Treeview(frame, columns=cols, show="headings", height=20)
        for col, w in zip(cols, [130, 100, 200, 120, 100, 100]):
            tree.heading(col, text=col)
            tree.column(col, width=w)
        tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

        conn = get_connection()
        rows = conn.execute("""
            SELECT d.doc_number, d.doc_date,
                COALESCE((SELECT name FROM clients WHERE id=d.client_id), '-'),
                d.total_ttc, d.due_date, d.status
            FROM documents d WHERE d.doc_type='Devis'
            ORDER BY d.created_at DESC LIMIT 50
        """).fetchall()
        for r in rows:
            tree.insert("", tk.END, values=r)
        conn.close()

    # ─── BANQUE ──────────────────────────────────────
    def _init_banque(self):
        frame = tk.Frame(self.notebook, bg="white")
        self._add_page("Banque", frame)

        tk.Label(frame, text="Rapprochement bancaire", font=("Arial", 14, "bold"),
                bg="white").pack(pady=10)

        cols = ("Date", "Libellé", "Montant", "Type", "Pointé")
        tree = ttk.Treeview(frame, columns=cols, show="headings", height=15)
        for col, w in zip(cols, [100, 300, 120, 100, 80]):
            tree.heading(col, text=col)
            tree.column(col, width=w)
        tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

    # ─── TVA ─────────────────────────────────────────
    def _init_tva(self):
        frame = tk.Frame(self.notebook, bg="white")
        self._add_page("TVA", frame)

        tk.Label(frame, text="Déclarations TVA", font=("Arial", 14, "bold"),
                bg="white").pack(pady=10)

        # Current period summary
        sum_frame = tk.Frame(frame, bg="white")
        sum_frame.pack(fill=tk.X, padx=20, pady=10)

        conn = get_connection()
        row = conn.execute("""
            SELECT COALESCE(SUM(total_tva), 0),
                   COALESCE(SUM(total_ht), 0)
            FROM documents WHERE doc_type='Facture' AND status='Validé'
        """).fetchone()
        conn.close()

        for i, (label, value) in enumerate([
            ("TVA collectée", format_mad(row[0])),
            ("Base HT", format_mad(row[1])),
        ]):
            card = tk.Frame(sum_frame, bg="#f8f9fa", relief=tk.RAISED, bd=1)
            card.grid(row=0, column=i, padx=10, sticky="nsew")
            sum_frame.grid_columnconfigure(i, weight=1)
            tk.Label(card, text=label, bg="#f8f9fa", font=("Arial", 9)).pack(pady=5)
            tk.Label(card, text=f"{value} MAD", bg="#f8f9fa",
                    font=("Arial", 16, "bold")).pack(pady=5)

        # Declaration history
        cols = ("Période", "TVA collectée", "TVA déductible", "TVA nette", "Statut", "Date limite")
        tree = ttk.Treeview(frame, columns=cols, show="headings", height=10)
        for col, w in zip(cols, [120, 120, 120, 120, 100, 100]):
            tree.heading(col, text=col)
            tree.column(col, width=w)
        tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

    # ─── PAIE ────────────────────────────────────────
    def _init_paie(self):
        frame = tk.Frame(self.notebook, bg="white")
        self._add_page("Paie", frame)

        toolbar = tk.Frame(frame, bg="white")
        toolbar.pack(fill=tk.X, padx=10, pady=5)
        tk.Button(toolbar, text="➕ Nouveau bulletin", command=self._add_bulletin,
                 bg="#28a745", fg="white", padx=10).pack(side=tk.LEFT, padx=2)

        cols = ("Employé", "Mois", "Année", "Salaire brut", "Net à payer", "Statut")
        self.paie_tree = ttk.Treeview(frame, columns=cols, show="headings", height=15)
        for col, w in zip(cols, [150, 80, 80, 120, 120, 100]):
            self.paie_tree.heading(col, text=col)
            self.paie_tree.column(col, width=w)
        self.paie_tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

    def _add_bulletin(self):
        win = tk.Toplevel(self.root)
        win.title("Bulletin de paie")
        win.geometry("600x700")
        win.transient(self.root)
        win.grab_set()

        main = tk.Frame(win, padx=20, pady=10)
        main.pack(fill=tk.BOTH, expand=True)

        entries = {}
        row = 0
        # Employee info
        tk.Label(main, text="Employé:", font=("Arial", 10, "bold")).grid(row=row, column=0, columnspan=2, sticky="w")
        row += 1
        for label, key in [
            ("Nom complet", "name"), ("CIN", "cin"), ("N° CNSS", "cnss_num"),
            ("Fonction", "fonction"), ("Date entrée", "date_entree"),
            ("Mois", "mois"), ("Année", "annee"),
        ]:
            tk.Label(main, text=label).grid(row=row, column=0, sticky="w", pady=2)
            e = tk.Entry(main, width=30)
            e.grid(row=row, column=1, padx=5, pady=2)
            if key == "mois":
                e.insert(0, str(datetime.now().month))
            elif key == "annee":
                e.insert(0, str(datetime.now().year))
            elif key == "date_entree":
                e.insert(0, "01/01/2024")
            entries[key] = e
            row += 1

        # Earnings
        tk.Label(main, text="Éléments de paie:", font=("Arial", 10, "bold")).grid(row=row, column=0, columnspan=2, sticky="w")
        row += 1
        for label, key in [
            ("Salaire de base", "salaire_base"), ("HS 25% (heures)", "hs_25"),
            ("HS 50% (heures)", "hs_50"), ("Prime ancienneté", "prime_anciennete"),
            ("Autres primes", "autres_primes"), ("Indemnités", "indemnites"),
            ("Avances", "avances"),
        ]:
            tk.Label(main, text=label).grid(row=row, column=0, sticky="w", pady=2)
            e = tk.Entry(main, width=20)
            e.grid(row=row, column=1, padx=5, pady=2)
            e.insert(0, "0")
            entries[key] = e
            row += 1

        # Results
        result_frame = tk.LabelFrame(main, text="Résultat", padx=10, pady=5)
        result_frame.grid(row=row, column=0, columnspan=2, sticky="ew", pady=10)
        self._paie_result = tk.Label(result_frame, text="Saisissez les montants pour calculer",
                                     font=("Arial", 10))
        self._paie_result.pack()

        def calculate():
            try:
                base = float(entries["salaire_base"].get() or 0)
                hs25 = float(entries["hs_25"].get() or 0)
                hs50 = float(entries["hs_50"].get() or 0)
                anc = float(entries["prime_anciennete"].get() or 0)
                primes = float(entries["autres_primes"].get() or 0)
                indemn = float(entries["indemnites"].get() or 0)
                avances = float(entries["avances"].get() or 0)

                taux_horaire = base / 160 if base else 0
                mt_hs25 = hs25 * taux_horaire * 1.25
                mt_hs50 = hs50 * taux_horaire * 1.50
                brut = base + mt_hs25 + mt_hs50 + anc + primes + indemn

                base_cnss = min(brut, CNSS_PLAFOND)
                base_amo = min(brut, AMO_PLAFOND)
                cnss = round(base_cnss * 0.0448, 2)
                amo = round(base_amo * 0.0226, 2)
                net_avant_ir = brut - cnss - amo

                # IR simplifié (mensuel)
                ir_annuel = net_avant_ir * 12
                ir = 0
                for min_r, max_r, taux, ded in IR_BAREME:
                    if min_r <= ir_annuel <= max_r:
                        ir = round((ir_annuel * taux - ded) / 12, 2)
                        break
                ir = max(0, ir)

                net = round(net_avant_ir - ir - avances, 2)
                cnss_pat = round(base_cnss * 0.0898, 2)
                amo_pat = round(base_amo * 0.0411, 2)
                fp = round(brut * 0.016, 2) if brut > 0 else 0
                cout = round(brut + cnss_pat + amo_pat + fp, 2)

                text = f"""Salaire brut: {brut:,.2f} MAD
            CNSS: {cnss:,.2f} | AMO: {amo:,.2f} | IR: {ir:,.2f}
            NET À PAYER: {net:,.2f} MAD
            Coût employeur: {cout:,.2f} MAD"""
                self._paie_result.config(text=text)

                # Store for save
                self._paie_calc = {
                    "brut": brut, "cnss": cnss, "amo": amo, "ir": ir,
                    "net": net, "cnss_pat": cnss_pat, "amo_pat": amo_pat,
                    "fp": fp, "cout": cout,
                }
            except Exception as e:
                Messagebox.show_warning(f"Erreur de calcul: {e}", "Erreur")

        def save():
            if not hasattr(self, "_paie_calc"):
                Messagebox.show_warning("Calculez d'abord le bulletin.", "Attention")
                return
            c = self._paie_calc
            conn = get_connection()
            try:
                mois = int(entries["mois"].get())
                annee = int(entries["annee"].get())
            except:
                Messagebox.show_warning("Mois/Année invalides.", "Erreur")
                return
            conn.execute("""INSERT INTO paie_bulletins
                (employe_name, cin, cnss_num, fonction, date_entree, mois, annee,
                 salaire_base, hs_25, hs_50, prime_anciennete, autres_primes, indemnites,
                 salaire_brut, cnss_salarial, amo_salarial, ir_salaire, avances,
                 net_a_payer, cnss_patronal, amo_patronal, formation_pro, cout_total, statut)
                VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                (entries["name"].get(), entries["cin"].get(), entries["cnss_num"].get(),
                 entries["fonction"].get(), entries["date_entree"].get(),
                 mois, annee, float(entries["salaire_base"].get() or 0),
                 float(entries["hs_25"].get() or 0), float(entries["hs_50"].get() or 0),
                 float(entries["prime_anciennete"].get() or 0),
                 float(entries["autres_primes"].get() or 0),
                 float(entries["indemnites"].get() or 0),
                 c["brut"], c["cnss"], c["amo"], c["ir"],
                 float(entries["avances"].get() or 0),
                 c["net"], c["cnss_pat"], c["amo_pat"], c["fp"], c["cout"], "Validé"))
            conn.commit()
            conn.close()
            win.destroy()
            self._refresh_paie()

        btn_frame = tk.Frame(main)
        btn_frame.grid(row=row + 1, column=0, columnspan=2, pady=10)
        tk.Button(btn_frame, text="🔢 Calculer", command=calculate,
                 bg="#17a2b8", fg="white", padx=15).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="💾 Enregistrer", command=save,
                 bg="#28a745", fg="white", padx=15).pack(side=tk.LEFT, padx=5)

    def _refresh_paie(self):
        for item in self.paie_tree.get_children():
            self.paie_tree.delete(item)
        conn = get_connection()
        rows = conn.execute("""
            SELECT employe_name, mois, annee, salaire_brut, net_a_payer, statut
            FROM paie_bulletins ORDER BY annee DESC, mois DESC LIMIT 50
        """).fetchall()
        for r in rows:
            self.paie_tree.insert("", tk.END, values=r)
        conn.close()

    # ─── PLAN COMPTABLE ──────────────────────────────
    def _init_plan_comptable(self):
        frame = tk.Frame(self.notebook, bg="white")
        self._add_page("Plan comptable", frame)

        tk.Label(frame, text="Plan Comptable Marocain (PCM)", font=("Arial", 14, "bold"),
                bg="white").pack(pady=10)

        cols = ("N° Compte", "Intitulé", "Classe", "Type")
        self.pcm_tree = ttk.Treeview(frame, columns=cols, show="headings", height=25)
        for col, w in zip(cols, [120, 350, 80, 100]):
            self.pcm_tree.heading(col, text=col)
            self.pcm_tree.column(col, width=w)

        scroll = ttk.Scrollbar(frame, orient="vertical", command=self.pcm_tree.yview)
        self.pcm_tree.configure(yscrollcommand=scroll.set)
        self.pcm_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(10, 0), pady=5)
        scroll.pack(side=tk.RIGHT, fill=tk.Y, pady=5)

        # Load PCM data
        conn = get_connection()
        rows = conn.execute("SELECT account_num, account_name, classe, account_type FROM plan_comptable ORDER BY account_num").fetchall()
        for r in rows:
            tags = ()
            if r["classe"] == 1: tags = ("passif",)
            elif r["classe"] in (2, 3, 5): tags = ("actif",)
            elif r["classe"] == 6: tags = ("charge",)
            elif r["classe"] == 7: tags = ("produit",)
            self.pcm_tree.insert("", tk.END, values=(r["account_num"], r["account_name"],
                                                      f"Classe {r['classe']}", r["account_type"]), tags=tags)
        conn.close()

    # ─── RAPPORTS ────────────────────────────────────
    def _init_rapports(self):
        frame = tk.Frame(self.notebook, bg="white")
        self._add_page("Rapports", frame)

        tk.Label(frame, text="États financiers & Rapports", font=("Arial", 14, "bold"),
                bg="white").pack(pady=10)

        # Report buttons
        btn_frame = tk.Frame(frame, bg="white")
        btn_frame.pack(pady=20)

        reports = [
            ("📊 Balance générale", self._report_balance),
            ("📈 Grand livre", self._report_ledger),
            ("📋 Bilan", self._report_bilan),
            ("📋 CPC", self._report_cpc),
            ("💰 Déclaration TVA", self._report_tva),
            ("📊 Suivi trésorerie", self._report_tresorerie),
        ]

        for i, (text, cmd) in enumerate(reports):
            btn = tk.Button(btn_frame, text=text, command=cmd,
                           bg="#3498db", fg="white", width=30, padx=10, pady=5)
            btn.grid(row=i // 2, column=i % 2, padx=10, pady=5)

        # Quick balances
        tk.Label(frame, text="Aperçu rapide", font=("Arial", 11, "bold"),
                bg="white").pack(pady=(20, 5))

        cols = ("Compte", "Intitulé", "Débit", "Crédit")
        tree = ttk.Treeview(frame, columns=cols, show="headings", height=10)
        for col, w in zip(cols, [100, 250, 120, 120]):
            tree.heading(col, text=col)
            tree.column(col, width=w)
        tree.pack(fill=tk.BOTH, expand=True, padx=20, pady=5)

    def _report_balance(self):
        conn = get_connection()
        rows = conn.execute("""
            SELECT p.account_num, p.account_name,
                COALESCE(SUM(e.debit), 0),
                COALESCE(SUM(e.credit), 0)
            FROM plan_comptable p
            LEFT JOIN ecritures e ON p.account_num = e.compte_num
            GROUP BY p.account_num
            ORDER BY p.account_num
        """).fetchall()
        conn.close()

        win = tk.Toplevel(self.root)
        win.title("Balance générale")
        win.geometry("900x600")
        win.transient(self.root)

        main = tk.Frame(win, padx=20, pady=10)
        main.pack(fill=tk.BOTH, expand=True)

        tk.Label(main, text="BALANCE GÉNÉRALE", font=("Arial", 14, "bold")).pack()

        tree = ttk.Treeview(main, columns=("N°", "Compte", "Débit", "Crédit"), show="headings", height=20)
        for col, w in zip(["N°", "Compte", "Débit", "Crédit"], [100, 350, 150, 150]):
            tree.heading(col, text=col)
            tree.column(col, width=w)
        tree.pack(fill=tk.BOTH, expand=True, pady=10)

        total_debit = total_credit = 0
        for r in rows:
            tree.insert("", tk.END, values=(r[0], r[1], f"{r[2]:,.2f}", f"{r[3]:,.2f}"))
            total_debit += r[2]
            total_credit += r[3]

        tk.Label(main, text=f"Total Débit: {total_debit:,.2f} MAD  |  Total Crédit: {total_credit:,.2f} MAD",
                font=("Arial", 10, "bold")).pack()

    def _report_bilan(self):
        conn = get_connection()
        rows = conn.execute("""
            SELECT p.account_num, p.account_name, p.account_type,
                COALESCE(SUM(e.debit - e.credit), 0) as solde
            FROM plan_comptable p
            LEFT JOIN ecritures e ON p.account_num = e.compte_num
            WHERE p.classe IN (1, 2, 3, 4, 5)
            GROUP BY p.account_num
            ORDER BY p.account_num
        """).fetchall()
        conn.close()

        win = tk.Toplevel(self.root)
        win.title("Bilan")
        win.geometry("900x600")
        win.transient(self.root)

        main = tk.Frame(win, padx=20, pady=10)
        main.pack(fill=tk.BOTH, expand=True)
        tk.Label(main, text="BILAN (Actif / Passif)", font=("Arial", 14, "bold")).pack()

        tree = ttk.Treeview(main, columns=("Compte", "Intitulé", "Type", "Solde"), show="headings", height=20)
        for col, w in zip(["Compte", "Intitulé", "Type", "Solde"], [100, 300, 100, 150]):
            tree.heading(col, text=col)
            tree.column(col, width=w)

        total_actif = total_passif = 0
        for r in rows:
            tree.insert("", tk.END, values=(r[0], r[1], r[2], f"{r[3]:,.2f}"))
            if r["account_type"] == "Actif":
                total_actif += r["solde"]
            else:
                total_passif += r["solde"]
        tree.pack(fill=tk.BOTH, expand=True, pady=10)
        tk.Label(main, text=f"Total Actif: {total_actif:,.2f} MAD  |  Total Passif: {total_passif:,.2f} MAD",
                font=("Arial", 11, "bold")).pack()

    def _report_cpc(self):
        conn = get_connection()
        rows = conn.execute("""
            SELECT p.account_num, p.account_name, p.account_type,
                COALESCE(SUM(e.debit - e.credit), 0) as solde
            FROM plan_comptable p
            LEFT JOIN ecritures e ON p.account_num = e.compte_num
            WHERE p.classe IN (6, 7)
            GROUP BY p.account_num
            ORDER BY p.classe, p.account_num
        """).fetchall()
        conn.close()

        win = tk.Toplevel(self.root)
        win.title("CPC")
        win.geometry("800x500")
        win.transient(self.root)

        main = tk.Frame(win, padx=20, pady=10)
        main.pack(fill=tk.BOTH, expand=True)
        tk.Label(main, text="COMPTE DE PRODUITS ET CHARGES", font=("Arial", 14, "bold")).pack()

        total_charges = total_produits = 0
        text_w = tk.Text(main, font=("Courier", 10), wrap=tk.NONE)
        text_w.pack(fill=tk.BOTH, expand=True, pady=10)

        text_w.insert(tk.END, f"{'CHARGES':<40} {'MONTANT':>15}\n")
        text_w.insert(tk.END, f"{'─'*55}\n")
        for r in rows:
            if r[2] == "Charge":
                text_w.insert(tk.END, f"{r[1]:<40} {r[3]:>15,.2f}\n")
                total_charges += r[3]

        text_w.insert(tk.END, f"\n{'PRODUITS':<40} {'MONTANT':>15}\n")
        text_w.insert(tk.END, f"{'─'*55}\n")
        for r in rows:
            if r[2] == "Produit":
                text_w.insert(tk.END, f"{r[1]:<40} {r[3]:>15,.2f}\n")
                total_produits += r[3]

        resultat = total_produits - total_charges
        text_w.insert(tk.END, f"\n{'═'*55}\n")
        text_w.insert(tk.END, f"{'Total charges':<40} {total_charges:>15,.2f}\n")
        text_w.insert(tk.END, f"{'Total produits':<40} {total_produits:>15,.2f}\n")
        text_w.insert(tk.END, f"{'═'*55}\n")
        text_w.insert(tk.END, f"{'RÉSULTAT NET':<40} {resultat:>15,.2f}\n")

    def _report_tva(self):
        conn = get_connection()
        row = conn.execute("""
            SELECT COALESCE(SUM(total_tva), 0), COALESCE(SUM(total_ht), 0)
            FROM documents WHERE doc_type='Facture' AND status='Validé'
        """).fetchone()
        conn.close()

        Messagebox.show_info(
            f"TVA COLLECTÉE: {row[0]:,.2f} MAD\n"
            f"Base HT: {row[1]:,.2f} MAD", "Déclaration TVA")

    def _report_tresorerie(self):
        conn = get_connection()
        row = conn.execute("""
            SELECT COALESCE(SUM(debit - credit), 0) FROM ecritures
            WHERE compte_num LIKE '5%'
        """).fetchone()
        conn.close()
        Messagebox.show_info(f"Trésorerie nette: {row[0]:,.2f} MAD", "Suivi trésorerie")

    def _report_ledger(self):
        Messagebox.show_info("Utilisez GnuCash ou Odoo pour le grand livre détaillé.\n"
                            "Fonctionnalité disponible dans la version complète.", "Grand livre")

    # ─── SETTINGS ────────────────────────────────────
    def _init_settings(self):
        frame = tk.Frame(self.notebook, bg="white")
        self._add_page("Paramètres", frame)

        tk.Label(frame, text="Paramètres de la société", font=("Arial", 14, "bold"),
                bg="white").pack(pady=10)

        conn = get_connection()
        co = conn.execute("SELECT * FROM company WHERE id=1").fetchone()
        conn.close()

        main = tk.Frame(frame, bg="white", padx=40)
        main.pack(fill=tk.BOTH, expand=True)

        entries = {}
        fields = [
            ("Raison sociale", "name", 50),
            ("Adresse", "address", 50),
            ("Ville", "city", 30),
            ("Téléphone", "phone", 20),
            ("Email", "email", 30),
            ("ICE", "ice", 20),
            ("RC", "rc", 20),
            ("IF", "if_fiscal", 20),
            ("Patente", "patente", 20),
            ("CNSS", "cnss", 20),
            ("Capital (MAD)", "capital", 15),
            ("Forme juridique", "juridical_form", 15),
            ("Banque", "bank_name", 30),
            ("RIB", "bank_rib", 30),
        ]
        for i, (label, key, w) in enumerate(fields):
            tk.Label(main, text=label).grid(row=i, column=0, sticky="w", pady=3)
            e = tk.Entry(main, width=w)
            e.grid(row=i, column=1, sticky="ew", padx=5, pady=3)
            if co and key in co.keys() and co[key]:
                e.insert(0, str(co[key]))
            entries[key] = e

        def save():
            conn = get_connection()
            q = "UPDATE company SET name=?, address=?, city=?, phone=?, email=?, ice=?, rc=?, if_fiscal=?, patente=?, cnss=?, capital=?, juridical_form=?, bank_name=?, bank_rib=? WHERE id=1"
            conn.execute(q, tuple(entries[k].get().strip() for k in
                ["name","address","city","phone","email","ice","rc","if_fiscal",
                 "patente","cnss","capital","juridical_form","bank_name","bank_rib"]))
            conn.commit()
            conn.close()
            self._load_company_info()
            Messagebox.show_info("Paramètres enregistrés.", "Succès")

        tk.Button(main, text="💾 Enregistrer", command=save,
                 bg="#28a745", fg="white", padx=20, pady=5).grid(row=len(fields), column=0, columnspan=2, pady=20)

    # ─── OTHER METHODS ───────────────────────────────
    def show_dashboard(self):
        self._refresh_dashboard()
        self._switch_page("Tableau de bord")

    def show_clients(self):
        self._refresh_clients()
        self._switch_page("Clients")

    def show_fournisseurs(self):
        self._switch_page("Fournisseurs")

    def show_factures(self):
        self._refresh_factures()
        self._switch_page("Factures")

    def show_devis(self):
        self._switch_page("Devis")

    def show_banque(self):
        self._switch_page("Banque")

    def show_tva(self):
        self._switch_page("TVA")

    def show_paie(self):
        self._refresh_paie()
        self._switch_page("Paie")

    def show_plan_comptable(self):
        self._switch_page("Plan comptable")

    def show_rapports(self):
        self._switch_page("Rapports")

    def show_settings(self):
        self._switch_page("Paramètres")

    def show_exercice(self):
        Messagebox.show_info("Exercice 2026 (01/01/2026 - 31/12/2026)", "Exercice comptable")

    def backup_database(self):
        default_name = f"backup_compta_{datetime.now().strftime('%Y%m%d')}.db"
        path = filedialog.asksaveasfilename(defaultextension=".db",
                                           initialfile=default_name,
                                           filetypes=[("SQLite DB", "*.db")])
        if path:
            import shutil
            shutil.copy2(DB_PATH, path)
            Messagebox.show_info(f"Base sauvegardée: {path}", "Sauvegarde")

    def restore_database(self):
        path = filedialog.askopenfilename(filetypes=[("SQLite DB", "*.db")])
        if path:
            if Messagebox.show_question("Restaurer remplacera les données actuelles. Continuer ?", "Confirmation"):
                import shutil
                shutil.copy2(path, DB_PATH)
                Messagebox.show_info("Base restaurée. Redémarrez l'application.", "Restauration")

    def _open_calculator(self):
        import subprocess
        subprocess.Popen("calc.exe")

    def _generate_pdfs(self):
        pdf_script = os.path.join(APP_DIR, "TOOLS", "scripts_python", "generate_fillable_pdfs.py")
        if os.path.exists(pdf_script):
            os.system(f'start cmd /k python "{pdf_script}"')
        else:
            Messagebox.show_info("Script non trouvé.", "Erreur")

    def _open_manual(self):
        for candidate in [
            os.path.join(APP_DIR, "_config", "manuel_comptabilite_maroc.md"),
            os.path.join(os.path.dirname(APP_DIR), "_config", "manuel_comptabilite_maroc.md"),
        ]:
            if os.path.exists(candidate):
                os.startfile(candidate)
                return
        Messagebox.show_info("Manuel non trouvé.", "Erreur")

    def _show_about(self):
        Messagebox.show_info(
            f"OpenSAGE Maroc v{APP_VERSION}\n\n"
            "Application de comptabilité conforme CGNC Maroc\n"
            "Développée pour les professionnels de la comptabilité\n\n"
            "Fonctionnalités:\n"
            "• Gestion clients/fournisseurs\n"
            "• Facturation & Devis\n"
            "• Paie avec calcul IR/CNSS\n"
            "• TVA & Déclarations\n"
            "• Plan comptable PCM\n"
            "• Bilan, CPC, Balance\n"
            "• Rapports & KPI\n\n"
            "© 2026 - Tous droits réservés",
            "À propos"
        )

    def run(self):
        self.show_dashboard()
        self.root.mainloop()


if __name__ == "__main__":
    app = OpenSageMarocApp()
    app.run()
