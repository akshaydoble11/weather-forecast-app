from tkinter import *
from tkinter import ttk
import requests

def data_get():
    try:
        city = com.get()

        data = requests.get("https://api.openweathermap.org/data/2.5/weather?q="+city+"&appid=d50414ef5e5eac5f958f7022596b80bf").json()

        w_label1.config(text=data["weather"][0]["main"])
        wb_label1.config(text=data["weather"][0]["description"])
        temp_label1.config(text=str(int(data["main"]["temp"] - 273.15)) + "°C")
        per_label1.config(text=str(data["main"]["pressure"]) + " hPa")

    except:
        w_label1.config(text="Error")
        wb_label1.config(text="Invalid City / API Issue")

# ---------------- WINDOW ----------------
win = Tk()
win.title("Weather Forecast App")
win.geometry("600x700")
win.config(bg="#0F172A")   # Dark Navy Background
win.resizable(False, False)

# ---------------- TITLE ----------------
title = Label(
    win,
    text="🌤 Weather Forecast",
    font=("Segoe UI", 24, "bold"),
    bg="#0F172A",
    fg="white"
)
title.pack(pady=20)

# ---------------- SEARCH FRAME ----------------
search_frame = Frame(win, bg="#1E293B", bd=0)
search_frame.pack(pady=10, padx=20, fill="x")

list_name = [
    "Andhra Pradesh", "Arunachal Pradesh", "Assam", "Bihar",
    "Chhattisgarh", "Goa", "Gujarat", "Haryana", "Himachal Pradesh",
    "Jammu and Kashmir", "Jharkhand", "Karnataka", "Kerala",
    "Madhya Pradesh", "Maharashtra", "Punjab", "Rajasthan",
    "Tamil Nadu", "Telangana", "Uttar Pradesh", "West Bengal"
]

com = ttk.Combobox(
    search_frame,
    values=list_name,
    font=("Segoe UI", 14),
    state="readonly"
)
com.pack(pady=15, padx=15, fill="x")

done_button = Button(
    search_frame,
    text="Get Weather",
    font=("Segoe UI", 14, "bold"),
    bg="#38BDF8",
    fg="black",
    activebackground="#0EA5E9",
    relief="flat",
    cursor="hand2",
    command=data_get
)
done_button.pack(pady=(0, 15))


# ---------------- WEATHER CARD ----------------
weather_card = Frame(win, bg="#1E293B", bd=0)
weather_card.pack(pady=20, padx=20, fill="both", expand=True)

# Weather Icon / Status
icon_label = Label(
    weather_card,
    text="☀",
    font=("Segoe UI Emoji", 50),
    bg="#1E293B",
    fg="yellow"
)
icon_label.pack(pady=10)

# Climate
w_label = Label(
    weather_card,
    text="Weather Climate",
    font=("Segoe UI", 16, "bold"),
    bg="#1E293B",
    fg="#94A3B8"
)
w_label.pack()

w_label1 = Label(
    weather_card,
    text="Sunny",
    font=("Segoe UI", 20, "bold"),
    bg="#1E293B",
    fg="white"
)
w_label1.pack(pady=5)

# Description
wb_label = Label(
    weather_card,
    text="Weather Description",
    font=("Segoe UI", 14),
    bg="#1E293B",
    fg="#94A3B8"
)
wb_label.pack()

wb_label1 = Label(
    weather_card,
    text="Clear Sky",
    font=("Segoe UI", 16),
    bg="#1E293B",
    fg="white"
)
wb_label1.pack(pady=5)

# Temperature
temp_label = Label(
    weather_card,
    text="Temperature",
    font=("Segoe UI", 14),
    bg="#1E293B",
    fg="#94A3B8"
)
temp_label.pack()

temp_label1 = Label(
    weather_card,
    text="32°C",
    font=("Segoe UI", 18, "bold"),
    bg="#1E293B",
    fg="#38BDF8"
)
temp_label1.pack(pady=5)

# Pressure
per_label = Label(
    weather_card,
    text="Pressure",
    font=("Segoe UI", 14),
    bg="#1E293B",
    fg="#94A3B8"
)
per_label.pack()

per_label1 = Label(
    weather_card,
    text="1012 hPa",
    font=("Segoe UI", 18, "bold"),
    bg="#1E293B",
    fg="#38BDF8"
)
per_label1.pack(pady=5)

win.mainloop()