import sys
try:
    import ttkbootstrap as tb
except Exception:
    tb = None
from tkinter import *
import requests
import tkinter as tk
from PIL import Image, ImageTk
from io import BytesIO
from pathlib import Path

# fenêtre principale
def main():
    window = Tk()
    try:
        window.iconbitmap(str(Path(__file__).resolve().parent / "nasa.ico"))
    except Exception:
        pass
    window.title('Image du jour')
    window.geometry("1000x800")
    window.configure(bg="#0B3D91")


# NOTE: consider moving the API key to an environment variable for security
API_KEY = "gW2Ejxn8gUyVLrdqirvluNlXojb2jlw8Z5Zx54gZ"
BASE_URL = "https://api.nasa.gov/planetary/apod"

def get_data(date=""):
    """Récupère les données de l'image du jour ou d'une date spécifique."""
    url = f"{BASE_URL}?api_key={API_KEY}"
    if date:
        url += f"&date={date}"
    response = requests.get(url)
    response.raise_for_status()
    return response.json()


def update_image(date=""):
    """Met à jour l'image, le titre, la date et la description."""
    try:
        data = get_data(date)
    except Exception as e:
        # display error message
        label_title.config(text=f"Erreur: {e}")
        return

    img_url = (data.get("hdurl") or data.get("url") or "")
    if img_url.lower().endswith(("jpg", "png", "jpeg")):
        try:
            resp = requests.get(img_url)
            resp.raise_for_status()
            img_data = Image.open(BytesIO(resp.content))
            img_data = img_data.resize((500, 350), Image.LANCZOS)
            img = ImageTk.PhotoImage(img_data)
            label_image.config(image=img, bg="#FFFFFF", text="")
            label_image.image = img
        except Exception:
            label_image.config(image="", text="Impossible de charger l'image", fg="white", bg="#0B3D91")
    else:
        label_image.config(image="", text="Pas d'image disponible", fg="white", bg="#0B3D91")

    # maj elements
    label_date.config(text=f"Date : {data.get('date', 'Inconnue')}")
    label_title.config(text=f"Titre : {data.get('title', 'Aucun titre')}")

    # maj description
    text_widget.config(state="normal", bg="#FFFFFF", fg="black")
    text_widget.delete("1.0", tk.END)
    text_widget.insert("1.0", data.get("explanation", "Aucune description disponible."))
    text_widget.config(state="disabled")


    frame_top = Frame(window, bg="#0B3D91")
    frame_top.pack(fill=X, pady=10)

    label_titre = Label(frame_top, text="Image Astronomique du Jour", font=("Helvetica", 24, "bold"), fg="white", bg="#0B3D91")
    label_titre.pack()

    frame_info = Frame(window, bg="#0B3D91")
    frame_info.pack(pady=5)

    label_date = Label(frame_info, text="Date : ", font=("Helvetica", 16), fg="white", bg="#0B3D91")
    label_date.grid(row=0, column=0, padx=5, sticky="w")

    # Calendrier
    if tb is not None:
        calendar = tb.DateEntry(frame_info, bootstyle="dark", dateformat="%Y-%m-%d")
        calendar.grid(row=0, column=1, padx=5, ipadx=5, ipady=3)
        btn_fetch = tb.Button(frame_info, text="Rechercher", command=lambda: update_image(calendar.entry.get()), bootstyle="primary")
        btn_fetch.grid(row=0, column=2, padx=5)
    else:
        # fallback: simple Entry where user types date YYYY-MM-DD
        calendar_var = tk.StringVar()
        calendar = tk.Entry(frame_info, textvariable=calendar_var)
        calendar.grid(row=0, column=1, padx=5, ipadx=5, ipady=3)
        btn_fetch = tk.Button(frame_info, text="Rechercher", command=lambda: update_image(calendar_var.get()))
        btn_fetch.grid(row=0, column=2, padx=5)

    label_title = Label(window, text="Titre : ", font=("Helvetica", 14, "bold"), fg="white", bg="#0B3D91", wraplength=800)
    label_title.pack(pady=5)

    label_image = Label(window, bg="#FFFFFF")
    label_image.pack(pady=5)

    # zone txt
    frame_text = Frame(window, bg="#FFFFFF")
    frame_text.pack(pady=5, padx=20, fill=BOTH, expand=True)

    text_widget = Text(frame_text, wrap="word", width=80, height=8, font=("Helvetica", 17), bg="#FFFFFF", fg="black", bd=0)
    text_widget.config(state="disabled")
    scrollbar = Scrollbar(frame_text, command=text_widget.yview)
    text_widget.config(yscrollcommand=scrollbar.set)

    text_widget.pack(side=LEFT, fill=BOTH, expand=True)
    scrollbar.pack(side=RIGHT, fill=Y)

    # chargement
    update_image()


    def return_to_index():
        window.destroy()
        import subprocess
        script_path = Path(__file__).resolve().parent / "index.py"
        subprocess.run([sys.executable, str(script_path)])


    if tb is not None:
        btn_return = tb.Button(window, text="Retour à l'accueil", command=return_to_index, bootstyle="secondary")
    else:
        btn_return = tk.Button(window, text="Retour à l'accueil", command=return_to_index)
    btn_return.pack(pady=10)

    # boucle
    window.mainloop()


if __name__ == '__main__':
    main()
