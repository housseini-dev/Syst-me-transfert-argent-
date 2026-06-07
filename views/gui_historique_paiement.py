import customtkinter as ctk
from tkinter import ttk
from models.paiement import historique_paiements


class GuiHistoriquePaiement(ctk.CTkToplevel):
    COLUMNS = ("ID Paiement", "Code Envoi", "Montant Payé", "Date Paiement", "Statut")

    def __init__(self, parent):
        super().__init__(parent)
        self.title("Historique des Paiements")
        self.geometry("800x460")
        self.grab_set()
        self._build_ui()

    def _build_ui(self):
        ctk.CTkLabel(self, text="Historique des Paiements",
                     font=("Arial", 16, "bold")).pack(pady=12)

        frame = ctk.CTkFrame(self)
        frame.pack(padx=10, pady=5, fill="both", expand=True)

        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview", background="#2b2b2b", foreground="white",
                        fieldbackground="#2b2b2b", rowheight=28)
        style.configure("Treeview.Heading", background="#1f538d", foreground="white")

        self.tree = ttk.Treeview(frame, columns=self.COLUMNS, show="headings")
        widths = [100, 140, 140, 180, 120]
        for col, w in zip(self.COLUMNS, widths):
            self.tree.heading(col, text=col)
            self.tree.column(col, width=w, anchor="center")

        scrollbar = ttk.Scrollbar(frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)
        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        ctk.CTkButton(self, text="Actualiser", command=self._charger).pack(pady=8)
        self._charger()

    def _charger(self):
        self.tree.delete(*self.tree.get_children())
        for row in historique_paiements():
            self.tree.insert("", "end", values=row)
