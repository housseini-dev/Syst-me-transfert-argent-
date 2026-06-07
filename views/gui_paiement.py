import customtkinter as ctk
from tkinter import messagebox
from models.paiement import verifier_transfert, effectuer_paiement
from models.recus import generer_recu_retrait


class GuiPaiement(ctk.CTkToplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Paiement / Retrait")
        self.geometry("600x560")
        self.resizable(False, False)
        self.grab_set()
        self._transfert_en_cours: dict | None = None
        self._build_ui()

    def _build_ui(self):
        ctk.CTkLabel(self, text="Paiement / Retrait de Transfert",
                     font=("Arial", 16, "bold")).pack(pady=15)

        search_frame = ctk.CTkFrame(self)
        search_frame.pack(padx=20, fill="x")

        fields = [
            ("Code d'envoi", "code"),
            ("Téléphone destinataire", "telephone"),
            ("Nom destinataire", "nom"),
            ("Prénom destinataire", "prenom"),
        ]
        self.search_entries = {}
        for label, key in fields:
            ctk.CTkLabel(search_frame, text=label).pack(anchor="w", padx=10, pady=(6, 0))
            e = ctk.CTkEntry(search_frame, width=520)
            e.pack(padx=10)
            self.search_entries[key] = e

        ctk.CTkButton(self, text="Rechercher", command=self._rechercher).pack(pady=12)

        self.info_frame = ctk.CTkFrame(self)
        self.info_frame.pack(padx=20, fill="x")
        self.label_info = ctk.CTkLabel(self.info_frame, text="", justify="left", wraplength=520)
        self.label_info.pack(padx=10, pady=10)

        self.btn_payer = ctk.CTkButton(
            self, text="Valider le paiement", fg_color="green",
            hover_color="#005000", state="disabled", command=self._payer
        )
        self.btn_payer.pack(pady=10)

    def _rechercher(self):
        data = {k: v.get().strip() for k, v in self.search_entries.items()}
        transfert = verifier_transfert(
            telephone=data["telephone"],
            nom=data["nom"],
            prenom=data["prenom"],
            code=data["code"]
        )
        if transfert:
            self._transfert_en_cours = transfert
            self.label_info.configure(
                text=(
                    f"Code         : {transfert['code_envoi']}\n"
                    f"Expéditeur   : {transfert['expediteur']}\n"
                    f"Destinataire : {transfert['destinataire']}\n"
                    f"Tél. Dest.   : {transfert['tel_destinataire']}\n"
                    f"Destination  : {transfert['ville']}, {transfert['pays']}\n"
                    f"Montant      : {transfert['montant']:,.0f} FCFA\n"
                    f"Statut       : {transfert['statut']}"
                ),
                text_color="white"
            )
            self.btn_payer.configure(state="normal")
        else:
            self._transfert_en_cours = None
            self.label_info.configure(text="Aucun transfert en attente trouvé.", text_color="orange")
            self.btn_payer.configure(state="disabled")

    def _payer(self):
        if not self._transfert_en_cours:
            return
        t = self._transfert_en_cours
        if effectuer_paiement(t["id_transfert"], t["montant"]):
            generer_recu_retrait(t)
            messagebox.showinfo(
                "Paiement effectué",
                f"Paiement validé pour le code {t['code_envoi']}.\nReçu généré dans receipts/retrait/",
                parent=self
            )
            self._transfert_en_cours = None
            self.label_info.configure(text="")
            self.btn_payer.configure(state="disabled")
            for e in self.search_entries.values():
                e.delete(0, "end")
        else:
            messagebox.showerror("Erreur", "Échec du paiement.", parent=self)
