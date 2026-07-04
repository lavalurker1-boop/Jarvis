import threading
import customtkinter as ctk
from PIL import Image
from datetime import datetime

from main import start_jarvis, stop_jarvis

# ---------------- SETTINGS ----------------

WIDTH = 1400
HEIGHT = 850

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# ---------------- WINDOW ----------------

app = ctk.CTk()

app.title("JARVIS")
app.geometry(f"{WIDTH}x{HEIGHT}")
app.resizable(False, False)

screen_width = app.winfo_screenwidth()
screen_height = app.winfo_screenheight()

x = (screen_width // 2) - (WIDTH // 2)
y = (screen_height // 2) - (HEIGHT // 2)

app.geometry(f"{WIDTH}x{HEIGHT}+{x}+{y}")

# ---------------- BACKGROUND ----------------

background_image = ctk.CTkImage(
    light_image=Image.open("assets/backgrounds/background.png"),
    dark_image=Image.open("assets/backgrounds/background.png"),
    size=(WIDTH, HEIGHT)
)

background = ctk.CTkLabel(
    app,
    image=background_image,
    text=""
)

background.place(x=0, y=0)

# ---------------- LOGO ----------------

logo_image = ctk.CTkImage(
    light_image=Image.open("assets/logo.png"),
    dark_image=Image.open("assets/logo.png"),
    size=(220, 80)
)

logo = ctk.CTkLabel(
    app,
    image=logo_image,
    text=""
)

logo.place(relx=0.5, y=35, anchor="n")

# ---------------- CLOCK ----------------

clock = ctk.CTkLabel(
    app,
    text="",
    font=("Segoe UI", 22, "bold"),
    text_color="#66CCFF",
    fg_color="transparent"
)

clock.place(x=1180, y=30)


def update_clock():
    current = datetime.now().strftime("%I:%M:%S %p")
    clock.configure(text=current)
    app.after(1000, update_clock)


update_clock()

# ---------------- STATUS ----------------

status_label = ctk.CTkLabel(
    app,
    text="OFFLINE",
    font=("Segoe UI", 24, "bold"),
    text_color="#00BFFF",
    fg_color="transparent"
)

status_label.place(relx=0.5, rely=0.62, anchor="center")

# ---------------- POWER BUTTON ----------------

power_image = ctk.CTkImage(
    light_image=Image.open("assets/icons/power.png"),
    dark_image=Image.open("assets/icons/power.png"),
    size=(120, 120)
)

power_state = False


def toggle_jarvis():
    global power_state

    power_state = not power_state

    if power_state:

        status_label.configure(
            text="ONLINE",
            text_color="#00FF99"
        )

        threading.Thread(
            target=start_jarvis,
            daemon=True
        ).start()

    else:

        status_label.configure(
            text="OFFLINE",
            text_color="#00BFFF"
        )

        stop_jarvis()


power_button = ctk.CTkButton(
    app,
    image=power_image,
    text="",
    width=120,
    height=120,
    fg_color="transparent",
    hover=False,
    command=toggle_jarvis
)

power_button.place(relx=0.5, rely=0.74, anchor="center")

# ---------------- RUN ----------------

app.mainloop()