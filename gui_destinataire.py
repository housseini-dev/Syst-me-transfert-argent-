import customtkinter as ctk
from tkinter import messagebox
from destinataire import  ajouter_destinataire,chercher_destinataire

# 🌙 Thème
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

BG = "#0b1c2d"

class GuiDestinataire(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("Gestion Destinataire")
        self.geometry("1000x600")
        self.configure(fg_color=BG)
        self.resizable(False, False)

        ctk.CTkLabel(
            self,
            text="DESTINATAIRE",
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
            messagebox.showerror("Erreur", " Attention !!! veullez inserez votre numéro de téléphone ")
            return

        # 🔍 Vérifier si le destinataire existe
        dest = chercher_destinataire_par_telephone(tel)

        if dest:
            messagebox.showinfo(
                "Identifié",
                f" bienvenue {dest['nom_destinataire']} {dest['prenom_destinataire']} "
            )
            return

        # ➕ Nouveau destinataire
        ok = ajouter_destinataire(
            self.nom.get(),
            self.prenom.get(),
            tel,
            self.piece.get()
        )

        if ok:
            messagebox.showinfo("Succès", "Destinataire enregistré :) ")
        else:
            messagebox.showerror("Erreur", "Échec enregistrement !!! ")

if __name__ == "__main__":
    GuiDestinataire().mainloop()
