import customtkinter as ctk
from tkinter import messagebox
from agence import ajouter_agence, chercher_agences, supprimer_agence

# ---------------- CONFIG THEME ----------------
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")

# ---------------- FENETRE ----------------
class GuiAgence(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("Gestion des Agences")
        self.geometry("900x550")
        self.resizable(False, False)

        # -------- TITRE --------
        ctk.CTkLabel(
            self,
            text="GESTION DES AGENCES",
            font=("Arial", 20, "bold")
        ).pack(pady=10)

        # -------- FORMULAIRE --------
        form = ctk.CTkFrame(self)
        form.pack(pady=10, padx=20, fill="x")

        self.entry_nom = ctk.CTkEntry(form, placeholder_text="Nom de l'agence")
        self.entry_nom.pack(pady=5, fill="x")

        self.entry_ville = ctk.CTkEntry(form, placeholder_text="Ville")
        self.entry_ville.pack(pady=5, fill="x")

        self.entry_pays = ctk.CTkEntry(form, placeholder_text="Pays")
        self.entry_pays.pack(pady=5, fill="x")

        ctk.CTkButton(
            form,
            text="Ajouter une agence",
            command=self.ajouter
        ).pack(pady=10)

        # -------- LISTE --------
        self.liste = ctk.CTkTextbox(self, height=180)
        self.liste.pack(padx=20, pady=10, fill="both")

        ctk.CTkButton(
            self,
            text="Supprimer une agence sélectionnée",
            fg_color="red",
            hover_color="#8b0000",
            command=self.supprimer
        ).pack(pady=5)

        self.charger()

    # ---------------- ACTIONS ----------------
    def charger(self):
        self.liste.delete("1.0", "end")
        for a in chercher_agences():
            self.liste.insert(
                "end",
                f"{a['id_agence']} | {a['nom_agence']} | {a['ville_agence']} | {a['pays_agence']}\n"
            )

    def ajouter(self):
        nom = self.entry_nom.get()
        ville = self.entry_ville.get()
        pays = self.entry_pays.get()

        if not nom or not ville or not pays:
            messagebox.showerror("Erreur", " sur vous plait !!! veuillez remplir Tous les champs")
            return

        if ajouter_agence(nom, ville, pays):
            messagebox.showinfo("Succès", "Agence ajoutée")
            self.entry_nom.delete(0, "end")
            self.entry_ville.delete(0, "end")
            self.entry_pays.delete(0, "end")
            self.charger()

    def supprimer(self):
        try:
            ligne = self.liste.get("insert linestart", "insert lineend")
            id_agence = int(ligne.split("|")[0].strip())
            supprimer_agence(id_agence)
            self.charger()
        except:
            messagebox.showerror("Erreur", "Sélectionne une agence à supprimer")

# ---------------- LANCEMENT ----------------
if __name__ == "__main__":
    GuiAgence().mainloop()
