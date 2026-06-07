import customtkinter as ctk
from tkinter import messagebox
from models.destination import ajouter_destination, lister_destinations


class GuiDestination(ctk.CTkToplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Gestion des Destinations")
        self.geometry("560x460")
        self.resizable(False, False)
        self.grab_set()
        self._build_ui()

    def _build_ui(self):
        ctk.CTkLabel(self, text="Gestion des Destinations", font=("Arial", 16, "bold")).pack(pady=15)

        frame_form = ctk.CTkFrame(self)
        frame_form.pack(padx=20, fill="x")

        ctk.CTkLabel(frame_form, text="Pays").pack(anchor="w", padx=10, pady=(8, 0))
        self.entry_pays = ctk.CTkEntry(frame_form, width=440)
        self.entry_pays.pack(padx=10)

        ctk.CTkLabel(frame_form, text="Ville").pack(anchor="w", padx=10, pady=(8, 0))
        self.entry_ville = ctk.CTkEntry(frame_form, width=440)
        self.entry_ville.pack(padx=10, pady=(0, 10))

        ctk.CTkButton(self, text="Ajouter destination", command=self._ajouter).pack(pady=10)

        ctk.CTkLabel(self, text="Destinations enregistrées :").pack(anchor="w", padx=20)
        self.textbox = ctk.CTkTextbox(self, width=520, height=180)
        self.textbox.pack(padx=20, pady=5)

        self._charger_destinations()

    def _ajouter(self):
        pays = self.entry_pays.get().strip()
        ville = self.entry_ville.get().strip()
        if not pays or not ville:
            messagebox.showerror("Erreur", "Veuillez renseigner le pays et la ville.", parent=self)
            return
        if ajouter_destination(pays, ville):
            messagebox.showinfo("Succès", f"Destination '{ville}, {pays}' ajoutée.", parent=self)
            self.entry_pays.delete(0, "end")
            self.entry_ville.delete(0, "end")
            self._charger_destinations()
        else:
            messagebox.showerror("Erreur", "Impossible d'ajouter la destination.", parent=self)

    def _charger_destinations(self):
        self.textbox.configure(state="normal")
        self.textbox.delete("1.0", "end")
        for dest in lister_destinations():
            self.textbox.insert("end", f"  {dest['pays']}  —  {dest['ville']}\n")
        self.textbox.configure(state="disabled")
