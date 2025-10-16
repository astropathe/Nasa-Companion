from pathlib import Path
from tkinter import Tk, Canvas, Button
import subprocess
import sys


def main():
    def ouvrir_image_quotidienne():
        # launch the daily image script with the same python executable
        script_path = Path(__file__).resolve().parent / "image_quotidienne.py"
        subprocess.Popen([sys.executable, str(script_path)])
        window.destroy()

    window = Tk()
    try:
        window.iconbitmap(str(Path(__file__).resolve().parent / "nasa.ico"))
    except Exception:
        # ignore if icon is missing or can't be loaded
        pass
    window.title('Menu')
    window.geometry("1689x950")
    window.configure(bg="#272034")

    canvas = Canvas(
        window,
        bg="#272034",
        height=950,
        width=1689,
        bd=0,
        highlightthickness=0,
        relief="ridge"
    )
    canvas.place(x=0, y=0)

    canvas.create_text(
        273.0,
        16.0,
        anchor="nw",
        text="Bienvenue sur NASA COMPANION",
        fill="#FFFFFF",
        font=("Trispace Regular", 64 * -1)
    )

    button_quotidienne = Button(
        window,
        text="Image Quotidienne",
        font=("Trispace Regular", 36),
        bg="#3A2E5A",
        fg="#FFFFFF",
        borderwidth=2,
        relief="solid",
        width=20,
        height=5,
        command=ouvrir_image_quotidienne
    )
    button_quotidienne.place(
        x=644,
        y=375
    )

    window.resizable(False, False)
    window.mainloop()


if __name__ == '__main__':
    main()
