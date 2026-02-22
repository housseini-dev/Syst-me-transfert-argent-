import customtkinter as ctk
from destination import ajouter_destination, chercher_destinations

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")

class GuiDestination(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("Gestion Destinations")
        self.geometry("1000x600")
        self.resizable(False, False)

        ctk.CTkLabel(
            self,
            text="DESTINATIONS (Pays & Villes)",
            font=("Arial", 20, "bold")
        ).pack(pady=15)

        self.pays = ctk.CTkEntry(self, placeholder_text="Pays", width=260)
        self.pays.pack(pady=6)

        self.ville = ctk.CTkEntry(self, placeholder_text="Ville", width=260)
        self.ville.pack(pady=6)

        ctk.CTkButton(
            self,
            text="Ajouter destination",
            command=self.ajouter
        ).pack(pady=10)

        self.liste = ctk.CTkTextbox(self, width=460, height=220)
        self.liste.pack(pady=10)

        self.charger()

    def ajouter(self):
        if ajouter_destination(self.pays.get(), self.ville.get()):
            self.charger()

    def charger(self):
        self.liste.delete("1.0", "end")
        for d in chercher_destinations():
            self.liste.insert(
                "end",
                f"{d['pays_destination']} - {d['ville_destination']}\n"
            )

if __name__ == "__main__":
    GuiDestination().mainloop()
