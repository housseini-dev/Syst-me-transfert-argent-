import customtkinter as ctk
from tkinter import messagebox
from expediteur import ajouter_expediteur, chercher_expediteur_par_telephone

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

BG = "#0b1c2d"

class GuiExpediteur(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("Gestion Expéditeur")
        self.geometry("1000x600")
        self.configure(fg_color=BG)
        self.resizable(False, False)

        ctk.CTkLabel(
            self,
            text="EXPÉDITEUR",
            font=ctk.CTkFont(size=22, weight="bold")
        ).pack(pady=20)

        self.nom = self.champ("Nom")
        self.prenom = self.champ("Prénom")
        self.telephone = self.champ("Téléphone")
        self.piece = self.champ("N° pièce d'identité")

        ctk.CTkButton(
            self,
            text="Enregistrer / Identifier",
            command=self.enregistrer
        ).pack(pady=20)

    def champ(self, placeholder):
        e = ctk.CTkEntry(self, placeholder_text=placeholder, width=280)
        e.pack(pady=8)
        return e

    def enregistrer(self):
        tel = self.telephone.get().strip()

        if not tel:
            messagebox.showerror("Erreur", "Attention !!! veuillez inserer le numéro de téléphone ")
            return

        # 🔍 Identifier automatiquement
        exp = chercher_expediteur_par_telephone(tel)

        if exp:
            messagebox.showinfo(
                "Identifié",
                f" Bienvenue {exp['nom_expediteur']} {exp['prenom_expediteur']} "
            )
            return

        # ➕ Nouveau expéditeur
        ok = ajouter_expediteur(
            self.nom.get(),
            self.prenom.get(),
            tel,
            self.piece.get()
        )

        if ok:
            messagebox.showinfo("Succès", "Expéditeur enregistré")
        else:
            messagebox.showerror("Erreur", "Échec enregistrement")

if __name__ == "__main__":
    GuiExpediteur().mainloop()
