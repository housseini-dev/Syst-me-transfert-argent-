import customtkinter as ctk
from tkinter import messagebox
from agent import (
    ajouter_agent,
    verifier_login,
    supprimer_agent,
    chercher_agent
    
)

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")


class GuiAgent(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("Gestion des Agents")
        self.geometry("1000x600")
        self.resizable(False, False)

        self.tentatives = 0

        # ---------------- TITRE ----------------
        ctk.CTkLabel(
            self,
            text="GESTION DES AGENTS",
            font=("Arial", 20, "bold")
        ).pack(pady=10)

        # ---------------- FORM AJOUT ----------------
        form = ctk.CTkFrame(self)
        form.pack(padx=20, pady=10, fill="x")

        self.nom = ctk.CTkEntry(form, placeholder_text="Nom")
        self.nom.grid(row=0, column=0, padx=5, pady=5)

        self.prenom = ctk.CTkEntry(form, placeholder_text="Prénom")
        self.prenom.grid(row=0, column=1, padx=5, pady=5)

        self.genre = ctk.CTkComboBox(form, values=["Homme", "Femme"])
        self.genre.grid(row=0, column=2, padx=5, pady=5)

        self.matricule = ctk.CTkEntry(form, placeholder_text="Matricule")
        self.matricule.grid(row=1, column=0, padx=5, pady=5)

        self.password = ctk.CTkEntry(
            form,
            placeholder_text="Mot de passe",
            show="*"
        )
        self.password.grid(row=1, column=1, padx=5, pady=5)

        self.var_show = ctk.IntVar(value=0)
        ctk.CTkCheckBox(
            form,
            text="Afficher",
            variable=self.var_show,
            command=self.toggle_password
        ).grid(row=1, column=2)

        ctk.CTkButton(
            form,
            text="Ajouter Agent",
            command=self.ajouter
        ).grid(row=2, column=0, columnspan=3, pady=10)

        # ---------------- LISTE ----------------
        self.liste = ctk.CTkTextbox(self, height=180)
        self.liste.pack(padx=20, pady=10, fill="both")

        ctk.CTkButton(
            self,
            text="Supprimer agent sélectionné",
            fg_color="red",
            hover_color="#8b0000",
            command=self.supprimer
        ).pack(pady=5)

        # ---------------- LOGIN ----------------
        login = ctk.CTkFrame(self)
        login.pack(pady=10)

        self.login_mat = ctk.CTkEntry(login, placeholder_text="Matricule")
        self.login_mat.grid(row=0, column=0, padx=5)

        self.login_pass = ctk.CTkEntry(login, placeholder_text="Mot de passe", show="*")
        self.login_pass.grid(row=0, column=1, padx=5)

        ctk.CTkButton(
            login,
            text="Connexion",
            command=self.login
        ).grid(row=0, column=2, padx=10)

        self.charger()

    # ---------------- FONCTIONS ----------------
    def toggle_password(self):
        self.password.configure(show="" if self.var_show.get() else "*")

    def charger(self):
        self.liste.delete("1.0", "end")
        for a in chercher_agent():
            self.liste.insert(
                "end",
                f"{a['id_agent']} | {a['nom_agent']} {a['prenom_agent']} | {a['matricule']}\n"
            )

    def ajouter(self):
        if ajouter_agent(
            self.nom.get(),
            self.prenom.get(),
            self.genre.get(),
            self.matricule.get(),
            self.password.get()
        ):
            messagebox.showinfo("Succès", "Agent ajouté")
            self.charger()

    def supprimer(self):
        try:
            ligne = self.liste.get("insert linestart", "insert lineend")
            id_agent = int(ligne.split("|")[0])
            supprimer_agent(id_agent)
            self.charger()
        except:
            messagebox.showerror("Erreur", "Sélection invalide")

    def login(self):
        if verifier_login(self.login_mat.get(), self.login_pass.get()):
            messagebox.showinfo("Succès", "Connexion réussie")
            self.tentatives = 0
        else:
            self.tentatives += 1
            messagebox.showerror("Erreur", "Identifiants incorrects")

            if self.tentatives >= 3:
                messagebox.showwarning(
                    "Bloqué",
                    "3 tentatives échouées, retour à l'accueil"
                )
                self.destroy()


if __name__ == "__main__":
    GuiAgent().mainloop()
