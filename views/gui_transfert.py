import customtkinter as ctk
from tkinter import messagebox
from models.expediteur import ajouter_expediteur
from models.destinataire import ajouter_destinataire
from models.destination import lister_pays, lister_villes_par_pays, get_id_destination
from models.transfert import creer_transfert
from models.recus import generer_recu_envoi
from models.transfert import chercher_transfert_par_code
import core.session as session


class GuiTransfert(ctk.CTkToplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Créer un Transfert")
        self.geometry("780x680")
        self.resizable(False, False)
        self.grab_set()
        self._build_ui()

    def _build_ui(self):
        ctk.CTkLabel(self, text="Nouveau Transfert", font=("Arial", 18, "bold")).pack(pady=12)

        content = ctk.CTkFrame(self)
        content.pack(padx=15, fill="both", expand=True)

        # --- Expéditeur ---
        exp_frame = ctk.CTkFrame(content)
        exp_frame.grid(row=0, column=0, padx=10, pady=8, sticky="nsew")
        ctk.CTkLabel(exp_frame, text="Expéditeur", font=("Arial", 14, "bold")).pack(pady=6)
        self.exp = self._make_person_form(exp_frame)

        # --- Destinataire ---
        dest_frame = ctk.CTkFrame(content)
        dest_frame.grid(row=0, column=1, padx=10, pady=8, sticky="nsew")
        ctk.CTkLabel(dest_frame, text="Destinataire", font=("Arial", 14, "bold")).pack(pady=6)
        self.dest = self._make_person_form(dest_frame)

        content.columnconfigure(0, weight=1)
        content.columnconfigure(1, weight=1)

        # --- Destination ---
        dest_geo_frame = ctk.CTkFrame(self)
        dest_geo_frame.pack(padx=15, fill="x", pady=4)
        ctk.CTkLabel(dest_geo_frame, text="Pays destination :").grid(row=0, column=0, padx=10, pady=6)
        self.combo_pays = ctk.CTkComboBox(dest_geo_frame, width=180, command=self._on_pays_change)
        self.combo_pays.grid(row=0, column=1, padx=5)
        ctk.CTkLabel(dest_geo_frame, text="Ville :").grid(row=0, column=2, padx=10)
        self.combo_ville = ctk.CTkComboBox(dest_geo_frame, width=180)
        self.combo_ville.grid(row=0, column=3, padx=5)

        # --- Montant & options ---
        opts_frame = ctk.CTkFrame(self)
        opts_frame.pack(padx=15, fill="x", pady=4)
        ctk.CTkLabel(opts_frame, text="Montant (FCFA) :").grid(row=0, column=0, padx=10, pady=8)
        self.entry_montant = ctk.CTkEntry(opts_frame, width=160)
        self.entry_montant.grid(row=0, column=1, padx=5)
        ctk.CTkLabel(opts_frame, text="Type :").grid(row=0, column=2, padx=10)
        self.combo_type = ctk.CTkComboBox(opts_frame, width=160, values=["National", "International"])
        self.combo_type.grid(row=0, column=3, padx=5)
        self.frais_inclus = ctk.BooleanVar(value=False)
        ctk.CTkCheckBox(opts_frame, text="Frais inclus dans le montant",
                        variable=self.frais_inclus).grid(row=1, column=0, columnspan=2, padx=10, pady=4)

        ctk.CTkButton(self, text="VALIDER LE TRANSFERT", height=42,
                      command=self._valider).pack(pady=14)

        self._charger_pays()

    @staticmethod
    def _make_person_form(parent) -> dict:
        entries = {}
        for label, key in [("Nom", "nom"), ("Prénom", "prenom"),
                            ("Téléphone", "telephone"), ("N° pièce", "num_piece")]:
            ctk.CTkLabel(parent, text=label).pack(anchor="w", padx=8)
            e = ctk.CTkEntry(parent, width=280)
            e.pack(padx=8, pady=(0, 6))
            entries[key] = e
        return entries

    def _charger_pays(self):
        pays = lister_pays()
        self.combo_pays.configure(values=pays)
        if pays:
            self.combo_pays.set(pays[0])
            self._on_pays_change(pays[0])

    def _on_pays_change(self, pays: str):
        villes = lister_villes_par_pays(pays)
        self.combo_ville.configure(values=villes)
        self.combo_ville.set(villes[0] if villes else "")

    def _get_person_data(self, entries: dict) -> dict:
        return {k: v.get().strip() for k, v in entries.items()}

    def _valider(self):
        exp_data = self._get_person_data(self.exp)
        dest_data = self._get_person_data(self.dest)
        pays = self.combo_pays.get()
        ville = self.combo_ville.get()
        montant_str = self.entry_montant.get().strip()
        type_transfert = self.combo_type.get()

        if not all(exp_data.values()) or not all(dest_data.values()):
            messagebox.showerror("Erreur", "Veuillez remplir toutes les informations expéditeur/destinataire.", parent=self)
            return
        if not pays or not ville:
            messagebox.showerror("Erreur", "Veuillez sélectionner un pays et une ville.", parent=self)
            return
        try:
            montant = float(montant_str)
            if montant <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Erreur", "Montant invalide.", parent=self)
            return

        id_exp = ajouter_expediteur(
            exp_data["nom"], exp_data["prenom"], exp_data["telephone"], exp_data["num_piece"]
        )
        id_dest = ajouter_destinataire(
            dest_data["nom"], dest_data["prenom"], dest_data["telephone"], dest_data["num_piece"]
        )
        id_destination = get_id_destination(pays, ville)

        if not id_exp or not id_dest or not id_destination:
            messagebox.showerror("Erreur", "Impossible d'identifier expéditeur, destinataire ou destination.", parent=self)
            return

        code = creer_transfert(
            id_expediteur=id_exp,
            id_destinataire=id_dest,
            id_destination=id_destination,
            id_agent=session.agent["id_agent"],
            id_agence=session.id_agence,
            montant=montant,
            type_transfert=type_transfert,
            frais_inclus=self.frais_inclus.get()
        )

        if code:
            transfert = chercher_transfert_par_code(code)
            if transfert:
                generer_recu_envoi(transfert)
            messagebox.showinfo(
                "Transfert créé",
                f"Transfert enregistré avec succès.\nCode d'envoi : {code}\nReçu généré dans receipts/envoi/",
                parent=self
            )
            self._reset_form()
        else:
            messagebox.showerror("Erreur", "Échec de la création du transfert.", parent=self)

    def _reset_form(self):
        for entries in (self.exp, self.dest):
            for entry in entries.values():
                entry.delete(0, "end")
        self.entry_montant.delete(0, "end")
