import customtkinter as ctk
from tkinter import messagebox
from models.destinataire import ajouter_destinataire, chercher_destinataire_par_telephone


class GuiDestinataire(ctk.CTkToplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Gestion des Destinataires")
        self.geometry("500x380")
        self.resizable(False, False)
        self.grab_set()
        self._build_ui()

    def _build_ui(self):
        ctk.CTkLabel(self, text="Enregistrer / Identifier un Destinataire",
                     font=("Arial", 16, "bold")).pack(pady=15)

        frame = ctk.CTkFrame(self)
        frame.pack(padx=20, fill="x")

        fields = [("Nom", "nom"), ("Prénom", "prenom"),
                  ("Téléphone", "telephone"), ("N° pièce d'identité", "num_piece")]
        self.entries = {}
        for label, key in fields:
            ctk.CTkLabel(frame, text=label).pack(anchor="w", padx=10, pady=(8, 0))
            entry = ctk.CTkEntry(frame, width=440)
            entry.pack(padx=10)
            self.entries[key] = entry

        ctk.CTkButton(self, text="Enregistrer / Identifier", command=self._enregistrer).pack(pady=20)
        self.label_resultat = ctk.CTkLabel(self, text="")
        self.label_resultat.pack()

    def _enregistrer(self):
        data = {k: v.get().strip() for k, v in self.entries.items()}
        if not data["telephone"]:
            messagebox.showerror("Erreur", "Le téléphone est obligatoire.", parent=self)
            return
        existing = chercher_destinataire_par_telephone(data["telephone"])
        if existing:
            self.label_resultat.configure(
                text=f"Destinataire identifié : {existing['nom']} {existing['prenom']}",
                text_color="green"
            )
        else:
            if not all(data.values()):
                messagebox.showerror("Erreur", "Tous les champs sont requis.", parent=self)
                return
            id_dest = ajouter_destinataire(
                data["nom"], data["prenom"], data["telephone"], data["num_piece"]
            )
            if id_dest:
                self.label_resultat.configure(
                    text=f"Destinataire enregistré (ID: {id_dest})", text_color="green"
                )
            else:
                self.label_resultat.configure(text="Erreur lors de l'enregistrement.", text_color="red")
