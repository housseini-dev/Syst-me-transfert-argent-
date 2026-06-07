import customtkinter as ctk
from tkinter import messagebox
from models.agent import ajouter_agent, supprimer_agent, lister_agents


class GuiAgent(ctk.CTkToplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Gestion des Agents")
        self.geometry("700x580")
        self.resizable(False, False)
        self.grab_set()
        self._build_ui()

    def _build_ui(self):
        ctk.CTkLabel(self, text="Gestion des Agents", font=("Arial", 16, "bold")).pack(pady=12)

        tabs = ctk.CTkTabview(self)
        tabs.pack(padx=15, fill="both", expand=True)
        tabs.add("Ajouter un agent")
        tabs.add("Liste des agents")

        self._build_form(tabs.tab("Ajouter un agent"))
        self._build_list(tabs.tab("Liste des agents"))

    # --- Onglet Ajouter ---
    def _build_form(self, parent):
        fields = [
            ("Nom", "nom"), ("Prénom", "prenom"),
            ("Téléphone", "telephone"), ("Email", "email"), ("Rôle", "role")
        ]
        self.form_entries = {}
        for label, key in fields:
            ctk.CTkLabel(parent, text=label).pack(anchor="w", padx=20, pady=(8, 0))
            e = ctk.CTkEntry(parent, width=400)
            e.pack(padx=20)
            self.form_entries[key] = e

        ctk.CTkLabel(parent, text="Mot de passe").pack(anchor="w", padx=20, pady=(8, 0))
        pwd_frame = ctk.CTkFrame(parent, fg_color="transparent")
        pwd_frame.pack(padx=20, anchor="w")
        self.entry_pwd = ctk.CTkEntry(pwd_frame, width=350, show="*")
        self.entry_pwd.pack(side="left")
        self.btn_toggle = ctk.CTkButton(pwd_frame, text="Afficher", width=80,
                                        command=self._toggle_pwd)
        self.btn_toggle.pack(side="left", padx=8)

        ctk.CTkButton(parent, text="Ajouter l'agent", command=self._ajouter).pack(pady=16)

    def _toggle_pwd(self):
        if self.entry_pwd.cget("show") == "*":
            self.entry_pwd.configure(show="")
            self.btn_toggle.configure(text="Masquer")
        else:
            self.entry_pwd.configure(show="*")
            self.btn_toggle.configure(text="Afficher")

    def _ajouter(self):
        data = {k: v.get().strip() for k, v in self.form_entries.items()}
        pwd = self.entry_pwd.get().strip()
        if not all(data.values()) or not pwd:
            messagebox.showerror("Erreur", "Tous les champs sont obligatoires.", parent=self)
            return
        if ajouter_agent(data["nom"], data["prenom"], data["telephone"],
                         data["email"], data["role"], pwd):
            messagebox.showinfo("Succès", "Agent ajouté avec succès.", parent=self)
            for e in self.form_entries.values():
                e.delete(0, "end")
            self.entry_pwd.delete(0, "end")
            self._rafraichir_liste()
        else:
            messagebox.showerror("Erreur", "Impossible d'ajouter l'agent.", parent=self)

    # --- Onglet Liste ---
    def _build_list(self, parent):
        self.list_frame = ctk.CTkScrollableFrame(parent, height=380)
        self.list_frame.pack(padx=10, pady=10, fill="both", expand=True)
        self._rafraichir_liste()

    def _rafraichir_liste(self):
        for widget in self.list_frame.winfo_children():
            widget.destroy()
        for agent in lister_agents():
            row = ctk.CTkFrame(self.list_frame)
            row.pack(fill="x", pady=3, padx=5)
            ctk.CTkLabel(
                row,
                text=f"{agent['nom']} {agent['prenom']}  |  {agent['telephone']}  |  {agent['role']}"
            ).pack(side="left", padx=10)
            ctk.CTkButton(
                row, text="Supprimer", fg_color="red", hover_color="#8B0000",
                width=90, command=lambda a=agent: self._supprimer(a)
            ).pack(side="right", padx=10)

    def _supprimer(self, agent: dict):
        if messagebox.askyesno("Confirmation",
                               f"Supprimer {agent['nom']} {agent['prenom']} ?", parent=self):
            if supprimer_agent(agent["id_agent"]):
                self._rafraichir_liste()
            else:
                messagebox.showerror("Erreur", "Impossible de supprimer l'agent.", parent=self)
