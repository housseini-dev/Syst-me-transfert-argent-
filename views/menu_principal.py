import customtkinter as ctk
from models.agence import get_nom_agence
import core.session as session


class MenuPrincipal(ctk.CTk):
    def __init__(self):
        super().__init__()
        agent = session.agent
        nom_agence = get_nom_agence(session.id_agence)
        self.title(f"Menu Principal — {nom_agence}")
        self.geometry("700x550")
        self.resizable(False, False)
        self._build_ui(agent, nom_agence)

    def _build_ui(self, agent: dict, nom_agence: str):
        ctk.CTkLabel(
            self,
            text=f"Bienvenue, {agent['prenom']} {agent['nom']}",
            font=("Arial", 18, "bold")
        ).pack(pady=(20, 4))
        ctk.CTkLabel(self, text=nom_agence, font=("Arial", 13)).pack(pady=(0, 20))

        menus = [
            ("Expéditeurs",            self._ouvrir_expediteur),
            ("Destinataires",          self._ouvrir_destinataire),
            ("Destinations",           self._ouvrir_destination),
            ("Créer un transfert",     self._ouvrir_transfert),
            ("Paiement / Retrait",     self._ouvrir_paiement),
            ("Historique transferts",  self._ouvrir_hist_transfert),
            ("Historique paiements",   self._ouvrir_hist_paiement),
            ("Reçus",                  self._ouvrir_recus),
            ("Gestion agents",         self._ouvrir_agent),
            ("Gestion agences",        self._ouvrir_agence),
        ]

        frame = ctk.CTkFrame(self)
        frame.pack(expand=True)
        for i, (label, cmd) in enumerate(menus):
            row, col = divmod(i, 2)
            ctk.CTkButton(frame, text=label, width=260, height=40, command=cmd).grid(
                row=row, column=col, padx=15, pady=8
            )

        ctk.CTkButton(
            self, text="Déconnexion", fg_color="red", hover_color="#8B0000",
            width=160, command=self._deconnecter
        ).pack(pady=20)

    def _ouvrir(self, cls):
        from tkinter import Toplevel
        win = cls()
        win.grab_set()

    def _ouvrir_expediteur(self):
        from views.gui_expediteur import GuiExpediteur
        GuiExpediteur(self)

    def _ouvrir_destinataire(self):
        from views.gui_destinataire import GuiDestinataire
        GuiDestinataire(self)

    def _ouvrir_destination(self):
        from views.gui_destination import GuiDestination
        GuiDestination(self)

    def _ouvrir_transfert(self):
        from views.gui_transfert import GuiTransfert
        GuiTransfert(self)

    def _ouvrir_paiement(self):
        from views.gui_paiement import GuiPaiement
        GuiPaiement(self)

    def _ouvrir_hist_transfert(self):
        from views.gui_historique_transfert import GuiHistoriqueTransfert
        GuiHistoriqueTransfert(self)

    def _ouvrir_hist_paiement(self):
        from views.gui_historique_paiement import GuiHistoriquePaiement
        GuiHistoriquePaiement(self)

    def _ouvrir_recus(self):
        from views.gui_recus import GuiRecus
        GuiRecus(self)

    def _ouvrir_agent(self):
        from views.gui_agent import GuiAgent
        GuiAgent(self)

    def _ouvrir_agence(self):
        from views.gui_agence import GuiAgence
        GuiAgence(self)

    def _deconnecter(self):
        session.agent = None
        self.destroy()
        from views.login import Login
        Login().mainloop()
