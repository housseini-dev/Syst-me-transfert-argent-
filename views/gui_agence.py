import customtkinter as ctk
from tkinter import messagebox
from models.agence import ajouter_agence, supprimer_agence, lister_agences


class GuiAgence(ctk.CTkToplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Gestion des Agences")
        self.geometry("660x520")
        self.resizable(False, False)
        self.grab_set()
        self._build_ui()

    def _build_ui(self):
        ctk.CTkLabel(self, text="Gestion des Agences", font=("Arial", 16, "bold")).pack(pady=12)

        form = ctk.CTkFrame(self)
        form.pack(padx=20, fill="x")

        for label, attr in [("Nom de l'agence", "entry_nom"),
                             ("Adresse", "entry_adresse"),
                             ("Téléphone", "entry_tel")]:
            ctk.CTkLabel(form, text=label).pack(anchor="w", padx=10, pady=(8, 0))
            entry = ctk.CTkEntry(form, width=520)
            entry.pack(padx=10)
            setattr(self, attr, entry)

        ctk.CTkButton(self, text="Ajouter l'agence", command=self._ajouter).pack(pady=12)

        ctk.CTkLabel(self, text="Agences enregistrées :").pack(anchor="w", padx=20)
        self.list_frame = ctk.CTkScrollableFrame(self, height=220)
        self.list_frame.pack(padx=20, pady=5, fill="both", expand=True)

        self._rafraichir_liste()

    def _ajouter(self):
        nom = self.entry_nom.get().strip()
        adresse = self.entry_adresse.get().strip()
        tel = self.entry_tel.get().strip()
        if not nom or not adresse or not tel:
            messagebox.showerror("Erreur", "Tous les champs sont obligatoires.", parent=self)
            return
        if ajouter_agence(nom, adresse, tel):
            messagebox.showinfo("Succès", "Agence ajoutée avec succès.", parent=self)
            self.entry_nom.delete(0, "end")
            self.entry_adresse.delete(0, "end")
            self.entry_tel.delete(0, "end")
            self._rafraichir_liste()
        else:
            messagebox.showerror("Erreur", "Impossible d'ajouter l'agence.", parent=self)

    def _rafraichir_liste(self):
        for widget in self.list_frame.winfo_children():
            widget.destroy()
        for agence in lister_agences():
            row = ctk.CTkFrame(self.list_frame)
            row.pack(fill="x", pady=3, padx=5)
            ctk.CTkLabel(
                row,
                text=f"{agence['nom']}  |  {agence['adresse']}  |  {agence['telephone']}"
            ).pack(side="left", padx=10)
            ctk.CTkButton(
                row, text="Supprimer", fg_color="red", hover_color="#8B0000",
                width=90, command=lambda a=agence: self._supprimer(a)
            ).pack(side="right", padx=10)

    def _supprimer(self, agence: dict):
        if messagebox.askyesno("Confirmation",
                               f"Supprimer l'agence '{agence['nom']}' ?", parent=self):
            if supprimer_agence(agence["id_agence"]):
                self._rafraichir_liste()
            else:
                messagebox.showerror("Erreur", "Impossible de supprimer l'agence.", parent=self)
