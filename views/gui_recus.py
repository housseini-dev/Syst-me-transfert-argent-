import customtkinter as ctk
from tkinter import ttk, messagebox
from models.transfert import lister_transferts_pour_recus
from models.recus import generer_recu_envoi, generer_recu_retrait


class GuiRecus(ctk.CTkToplevel):
    COLUMNS = ("Code", "Expéditeur", "Destinataire", "Montant", "Statut")

    def __init__(self, parent):
        super().__init__(parent)
        self.title("Génération de Reçus")
        self.geometry("900x560")
        self.grab_set()
        self._transferts: list = []
        self._build_ui()

    def _build_ui(self):
        ctk.CTkLabel(self, text="Reçus de Transferts",
                     font=("Arial", 16, "bold")).pack(pady=12)

        top = ctk.CTkFrame(self)
        top.pack(padx=10, fill="both", expand=True)

        # Tableau
        tree_frame = ctk.CTkFrame(top)
        tree_frame.pack(side="left", fill="both", expand=True, padx=(0, 5))

        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview", background="#2b2b2b", foreground="white",
                        fieldbackground="#2b2b2b", rowheight=26)
        style.configure("Treeview.Heading", background="#1f538d", foreground="white")

        self.tree = ttk.Treeview(tree_frame, columns=self.COLUMNS, show="headings", selectmode="browse")
        widths = [110, 150, 150, 100, 90]
        for col, w in zip(self.COLUMNS, widths):
            self.tree.heading(col, text=col)
            self.tree.column(col, width=w, anchor="center")
        self.tree.bind("<<TreeviewSelect>>", self._on_select)
        self.tree.pack(fill="both", expand=True)

        # Panneau détail
        detail_frame = ctk.CTkFrame(top, width=260)
        detail_frame.pack(side="right", fill="y")
        ctk.CTkLabel(detail_frame, text="Détail du transfert",
                     font=("Arial", 13, "bold")).pack(pady=8, padx=8)
        self.label_detail = ctk.CTkLabel(detail_frame, text="Sélectionnez un transfert",
                                         justify="left", wraplength=240, anchor="nw")
        self.label_detail.pack(padx=10, pady=5, anchor="nw")

        # Boutons
        btn_frame = ctk.CTkFrame(self)
        btn_frame.pack(pady=10)
        ctk.CTkButton(btn_frame, text="Reçu d'envoi", width=200,
                      command=self._generer_envoi).pack(side="left", padx=10)
        ctk.CTkButton(btn_frame, text="Reçu de retrait", width=200,
                      fg_color="#1a6a1a", hover_color="#0d4d0d",
                      command=self._generer_retrait).pack(side="left", padx=10)
        ctk.CTkButton(btn_frame, text="Actualiser", width=120,
                      command=self._charger).pack(side="left", padx=10)

        self._charger()

    def _charger(self):
        self.tree.delete(*self.tree.get_children())
        self._transferts = lister_transferts_pour_recus()
        for t in self._transferts:
            self.tree.insert("", "end", values=(
                t["code_envoi"], t["expediteur"], t["destinataire"],
                f"{t['montant']:,.0f}", t["statut"]
            ))

    def _selected_transfert(self) -> dict | None:
        sel = self.tree.selection()
        if not sel:
            messagebox.showwarning("Avertissement", "Sélectionnez un transfert.", parent=self)
            return None
        idx = self.tree.index(sel[0])
        return self._transferts[idx]

    def _on_select(self, _event):
        sel = self.tree.selection()
        if not sel:
            return
        idx = self.tree.index(sel[0])
        t = self._transferts[idx]
        self.label_detail.configure(
            text=(
                f"Code    : {t['code_envoi']}\n"
                f"Exp.    : {t['expediteur']}\n"
                f"Dest.   : {t['destinataire']}\n"
                f"Pays    : {t['pays']}\n"
                f"Ville   : {t['ville']}\n"
                f"Montant : {t['montant']:,.0f} FCFA\n"
                f"Frais   : {t.get('frais', 0):,.0f} FCFA\n"
                f"Statut  : {t['statut']}"
            )
        )

    def _generer_envoi(self):
        t = self._selected_transfert()
        if t:
            path = generer_recu_envoi(t)
            messagebox.showinfo("Reçu généré", f"Reçu d'envoi créé :\n{path}", parent=self)

    def _generer_retrait(self):
        t = self._selected_transfert()
        if t:
            path = generer_recu_retrait(t)
            messagebox.showinfo("Reçu généré", f"Reçu de retrait créé :\n{path}", parent=self)
