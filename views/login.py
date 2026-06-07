import customtkinter as ctk
from tkinter import messagebox
from models.agent import verifier_agent
import core.session as session


class Login(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Connexion - Système de Transfert")
        self.geometry("420x320")
        self.resizable(False, False)
        self._build_ui()

    def _build_ui(self):
        ctk.CTkLabel(self, text="Connexion Agent", font=("Arial", 22, "bold")).pack(pady=30)

        ctk.CTkLabel(self, text="Téléphone").pack(anchor="w", padx=80)
        self.entry_tel = ctk.CTkEntry(self, width=260)
        self.entry_tel.pack(pady=(2, 10))

        ctk.CTkLabel(self, text="Mot de passe").pack(anchor="w", padx=80)
        self.entry_pwd = ctk.CTkEntry(self, width=260, show="*")
        self.entry_pwd.pack(pady=(2, 20))

        ctk.CTkButton(self, text="Se connecter", width=260, command=self._login).pack()

    def _login(self):
        tel = self.entry_tel.get().strip()
        pwd = self.entry_pwd.get().strip()
        if not tel or not pwd:
            messagebox.showerror("Erreur", "Veuillez remplir tous les champs.")
            return
        agent = verifier_agent(tel, pwd)
        if agent:
            session.agent = agent
            self.destroy()
            from views.menu_principal import MenuPrincipal
            MenuPrincipal().mainloop()
        else:
            messagebox.showerror("Erreur de connexion", "Téléphone ou mot de passe incorrect.")
