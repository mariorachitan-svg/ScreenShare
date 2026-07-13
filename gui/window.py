import customtkinter as ctk


def create_window():

    ctk.set_appearance_mode(
        "dark"
    )

    app = ctk.CTk()

    app.title(
        "ScreenShare"
    )

    app.geometry(
        "900x600"
    )

    label = ctk.CTkLabel(
        app,
        text="ScreenShare Ready"
    )

    label.pack(
        expand=True
    )

    return app
