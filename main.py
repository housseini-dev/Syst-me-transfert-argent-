import customtkinter as ctk
from views.login import Login

if __name__ == "__main__":
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")
    app = Login()
    app.mainloop()
