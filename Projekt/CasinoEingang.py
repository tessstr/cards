import tkinter as tk
from PIL import Image, ImageTk
from tkinter import ttk
import random

# Hauptfenster
fenster = tk.Tk()
fenster.title("FOSBOSCASINO")
fenster.geometry('1920x1080')

# Hintergrundbild einmalig laden und skalieren
hintergrund_bild = Image.open(
    r"C:\Users\valerii.petrovskii\PycharmProjects\Unterricht\Projekt\2115afcd6fd9eca096fe3b9b6062b922.jpeg"
)
hintergrund_bild = hintergrund_bild.resize((1920, 1080))
bg_image = ImageTk.PhotoImage(hintergrund_bild)

# ==========================================
# 1. HAUPTMENÜ FRAME
# ==========================================
main_frame = tk.Frame(fenster)
main_frame.pack(fill='both', expand=True)

# Hintergrund für das Hauptmenü
bg_label_main = tk.Label(main_frame, image=bg_image)
bg_label_main.place(x=0, y=0, relwidth=1, relheight=1)

label = tk.Label(main_frame, text='HERZLICH WILLKOMEN ZUR FOSBOSCASINO', font=('Arial', 50, 'bold'))
label.pack(pady=0)

def show_settings():
    main_frame.pack_forget()
    settings_frame.pack(fill='both', expand=True)

def show_balance():
    main_frame.pack_forget()
    balance_frame.pack(fill='both', expand=True)

def back_to_main():
    settings_frame.pack_forget()
    play_frame.pack_forget()
    balance_frame.pack_forget()
    genaubalance_frame.forget()
    exchange_frame.forget()
    top.pack_forget()
    main_frame.pack(fill='both', expand=True)

def check_your_balance():
    balance_frame.pack_forget()
    genaubalance_frame.pack(fill='both', expand=True)


def back_to_balance():
    genaubalance_frame.pack_forget()
    exchange_frame.pack_forget()
    balance_frame.pack(fill='both',expand=True)

def exchange_main():
    main_frame.pack_forget()
    exchange_frame.pack(fill='both', expand=True)


def exchange_balance():
    balance_frame.pack_forget()
    exchange_frame.pack(fill='both', expand=True)


def execute_custom_exchange():
    idx_from = combo_from.current()
    idx_to = combo_to.current()

    if idx_from == idx_to:
        lbl_exchange_status.config(text="Fehler: Bitte wähle zwei verschiedene Fächer!", fg="red")
        return

    raw_input_val = entry_points.get()

    try:
        points_to_exchange = int(raw_input_val)
    except ValueError:
        lbl_exchange_status.config(text="Fehler: Bitte gib eine ganze Zahl ein!", fg="red")
        return

    if points_to_exchange <= 0:
        lbl_exchange_status.config(text="Fehler: Die Punktzahl muss größer als 0 sein!", fg="red")
        return

    fach_from = faecher_liste[idx_from]
    fach_to = faecher_liste[idx_to]

    if fach_from["wert"] < points_to_exchange:
        lbl_exchange_status.config(
            text=f"Nicht genug Punkte! {fach_from['name']} hat nur {fach_from['wert']} Pkt.",
            fg="red"
        )
        return

    gewicht_from = (len(faecher_liste) + 1) - (idx_from + 1)
    gewicht_to = (len(faecher_liste) + 1) - (idx_to + 1)

    gained_points = int(points_to_exchange * (gewicht_from / gewicht_to))

    if gained_points < 1:
        lbl_exchange_status.config(text="Wechselkurs zu niedrig – ergibt 0 Punkte.", fg="red")
        return

    fach_from["wert"] -= points_to_exchange
    fach_to["wert"] = min(15, fach_to["wert"] + gained_points)

    berechne_balance()

    lbl_exchange_status.config(
        text=f"Erfolg! {fach_from['name']} (-{points_to_exchange}) ➔ {fach_to['name']} (+{gained_points})",
        fg="green"
    )


def quit():
    fenster.quit()


def lose():
    genaubalance_frame.pack_forget()
    settings_frame.pack_forget()
    balance_frame.pack_forget()
    main_frame.pack_forget()
    exchange_frame.pack_forget()
    horse_frame.pack_forget()
    lose_frame.pack(fill='both',expand=True)

def back_to_play_frame ():
    horse_frame.pack_forget()
    play_frame.pack(fill='both', expand=True)


def win():
    genaubalance_frame.pack_forget()
    settings_frame.pack_forget()
    balance_frame.pack_forget()
    main_frame.pack_forget()
    exchange_frame.pack_forget()
    horse_frame.pack_forget()

def show_games():
    main_frame.pack_forget()
    play_frame.pack(fill='both', expand=True)

def horse():
    play_frame.pack_forget()
    horse_frame.pack(fill='both', expand=True)


btn_play = tk.Button(main_frame, text='Play', font=('Arial', 20), width=30, height=2, command=show_games)
btn_play.pack(pady=50)

btn_balance = tk.Button(main_frame, text='Balance', font=('Arial', 20), width=30, height=2, command=show_balance)
btn_balance.pack(pady=50)

btn_exchange = tk.Button(main_frame, text='Exchange', font=('Arial', 20), width=30, height=2, command=exchange_main)
btn_exchange.pack(pady=50)

btn_quit = tk.Button(main_frame, text='Quit', font=('Arial', 20), width=20, height=2, command=quit)
btn_quit.pack(pady=50)




# ==========================================
# 1. Play FRAME
# ==========================================
play_frame = tk.Frame(fenster)

bg_label_play = tk.Label(play_frame, image=bg_image)
bg_label_play.place(x=0, y=0, relwidth=1, relheight=1)

lbl_play = tk.Label(play_frame, text="SPIELE", font=('Arial', 50, 'bold'))
lbl_play.pack(pady=0)

btn_horsebating = tk.Button(play_frame, text='Horse betting', font=('Arial', 20), width=20, height=2,command=horse )
btn_horsebating.pack(pady=50)

btn_roulette = tk.Button(play_frame, text='Roulette', font=('Arial', 20), width=20, height=2,)
btn_roulette.pack(pady=50)

btn_poker = tk.Button(play_frame, text='Poker', font=('Arial', 20), width=20, height=2,)
btn_poker.pack(pady=50)

btn_blackjack = tk.Button(play_frame, text='Blackjack', font=('Arial', 20), width=20, height=2,)
btn_blackjack.pack(pady=50)

btn_back_slots = tk.Button(play_frame, text='Slots', font=('Arial', 20), width=20, height=2,)
btn_back_slots.pack(pady=50)

btn_back_play = tk.Button(play_frame, text='Zurück', font=('Arial', 20), width=20, height=2, command=back_to_main)
btn_back_play.place(relx=1.0, rely=1.0, anchor='se', x=-10, y=-10)

# ==========================================
# 2. SETTINGS FRAME
# ==========================================
settings_frame = tk.Frame(fenster)

bg_label_settings = tk.Label(settings_frame, image=bg_image)
bg_label_settings.place(x=0, y=0, relwidth=1, relheight=1)

lbl_settings = tk.Label(settings_frame, text="Einstellungen", font=('Arial', 50, 'bold'))
lbl_settings.pack(pady= 0)

btn_back_settings = tk.Button(settings_frame, text='Zurück', font=('Arial', 20), width=20, height=2, command=back_to_main)
btn_back_settings.place(relx=1.0, rely=1.0, anchor='se', x=-10, y=-10)


# ==========================================
# 3. BALANCE FRAME
# ==========================================

# Fächer exakt nach deiner Wichtigkeit sortiert (1 bis 16)
faecher_liste = [
    {"name": "Mathe Abschluss", "wert": 15},  # P1  (Gewicht: 16)
    {"name": "Physik Abschluss", "wert": 15},  # P2  (Gewicht: 15)
    {"name": "Deutsch Abschluss", "wert": 15},  # P3  (Gewicht: 14)
    {"name": "Englisch Abschluss", "wert": 15},  # P4  (Gewicht: 13)
    {"name": "Mathe", "wert": 15},  # P5  (Gewicht: 12)
    {"name": "Physik", "wert": 0},  # P6  (Gewicht: 11)
    {"name": "Deutsch", "wert": 0},  # P7  (Gewicht: 10)
    {"name": "Englisch", "wert": 0},  # P8  (Gewicht: 9)
    {"name": "Fremdsprache", "wert": 0},  # P9  (Gewicht: 8)
    {"name": "Technologie", "wert": 0},  # P10 (Gewicht: 7)
    {"name": "Chemie", "wert": 0},  # P11 (Gewicht: 6)
    {"name": "Geschichte", "wert": 0},  # P12 (Gewicht: 5)
    {"name": "Mathe T", "wert": 0},  # P13 (Gewicht: 4)
    {"name": "PuG", "wert": 10},  # P14 (Gewicht: 3)
    {"name": "Ethik/Religion", "wert": 0},  # P15 (Gewicht: 2)
    {"name": "Sport", "wert": 0}  # P16 (Gewicht: 1)
]

anzahl_faecher = len(faecher_liste)
summe_gewichte = sum((anzahl_faecher + 1) - (i + 1) for i in range(anzahl_faecher))  # 136

summe_werte_gewichtet = 0


for index, fach in enumerate(faecher_liste):
    prioritaet = index + 1
    gewicht = (anzahl_faecher + 1) - prioritaet

    # Berechne den prozentualen Einfluss dieses Fachs auf das Gesamtergebnis
    einfluss_prozent = (gewicht / summe_gewichte) * 100


    summe_werte_gewichtet += fach["wert"] * gewicht

# Endberechnung
gesamt_balance = summe_werte_gewichtet / summe_gewichte



balance_frame = tk.Frame(fenster)

bg_label_balance = tk.Label(balance_frame, image=bg_image)
bg_label_balance.place(x=0, y=0, relwidth=1, relheight=1)

lbl_balance = tk.Label(balance_frame, text="Balance", font=('Arial', 50, 'bold'))
lbl_balance.pack(pady=0)

txt_balance = tk.Label(
    balance_frame,
    text=f"Gesamt Balance: {gesamt_balance:.2f}",
    font=('Arial', 30)
)
txt_balance.pack(pady=0)

btn_checkyourbalance = tk.Button(balance_frame, text='Dein Balance bettrachten', font=('Arial', 20), width=30, height=2, command=check_your_balance)
btn_checkyourbalance.pack(pady=50)

btn_exchange = tk.Button(balance_frame, text='Exchange', font=('Arial', 20), width=30, height=2, command=exchange_balance)
btn_exchange.pack(pady=50)

btn_back_balance = tk.Button(balance_frame, text='Zurück', font=('Arial', 20), width=20, height=2, command=back_to_main)
btn_back_balance.pack(pady=50)

# ==========================================
# 4. GENAUBALANCE FRAME (Eingabe & Übersicht)
# ==========================================

genaubalance_frame = tk.Frame(fenster)
# Hintergrundbild setzen
genaubalance_frame_settings = tk.Label(genaubalance_frame, image=bg_image)
genaubalance_frame_settings.place(x=0, y=0, relwidth=1, relheight=1)

# Titel oben
lbl_genau = tk.Label(genaubalance_frame, text="Detailübersicht", font=('Arial', 35, 'bold'))
lbl_genau.pack(pady=10)


# Funktion, um die Gesamtbalance zu berechnen (ohne Live-Eingabe)
def berechne_balance():
    global gesamt_balance
    summe_werte_gewichtet = 0
    for index, fach in enumerate(faecher_liste):
        prioritaet = index + 1
        gewicht = (anzahl_faecher + 1) - prioritaet

        # Wert direkt aus dem Fach-Dictionary holen (nicht mehr aus Entry)
        try:
            eingabe_wert = int(fach.get("wert", 0))
            if not (0 <= eingabe_wert <= 15):
                eingabe_wert = 0
        except ValueError:
            eingabe_wert = 0

        summe_werte_gewichtet += eingabe_wert * gewicht

    gesamt_balance = summe_werte_gewichtet / summe_gewichte
    if gesamt_balance <= 1.0:
        lose()
    elif gesamt_balance >= 13.7:
        win()

    # Farbe basierend auf dem kritischen Wert 4.00 bestimmen
    text_farbe = "red" if gesamt_balance < 4.00 else "green"

    # Labels updaten (falls txt_balance existiert)
    try:
        txt_balance.config(text=f"Gesamt Balance: {gesamt_balance:.2f}", fg=text_farbe)
    except NameError:
        pass

    lbl_live_gesamt_balance.config(text=f"Aktuelle Gesamtbalance: {gesamt_balance:.2f} Punkte", fg=text_farbe)


# --- SCROLL-SYSTEM (Canvas + Scrollbar) ---
canvas_container = tk.Frame(genaubalance_frame)
canvas_container.pack(expand=True, fill='both', padx=150, pady=10)
scrollbar = tk.Scrollbar(canvas_container, orient="vertical")
scrollbar.pack(side="right", fill="y")

canvas = tk.Canvas(canvas_container, yscrollcommand=scrollbar.set, highlightthickness=0)
canvas.pack(side="left", fill="both", expand=True)
scrollbar.config(command=canvas.yview)

tabelle_frame = tk.Frame(canvas)
canvas_window = canvas.create_window((0, 0), window=tabelle_frame, anchor="nw")

tabelle_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
canvas.bind("<Configure>", lambda e: canvas.itemconfig(canvas_window, width=e.width))


def _on_mousewheel(event):
    canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")


canvas.bind_all("<MouseWheel>", _on_mousewheel)
# --- SCROLL-SYSTEM ENDE ---

# Tabellenüberschriften
tk.Label(tabelle_frame, text="Priorität", font=('Arial', 12, 'bold'), width=8).grid(row=0, column=0, padx=5, pady=5)
tk.Label(tabelle_frame, text="Fachname", font=('Arial', 12, 'bold'), width=25, anchor="w").grid(row=0, column=1, padx=5,
                                                                                                pady=5)
tk.Label(tabelle_frame, text="Punkte (0-15)", font=('Arial', 12, 'bold'), width=15).grid(row=0, column=2, padx=5,
                                                                                         pady=5)
tk.Label(tabelle_frame, text="Gewicht", font=('Arial', 12, 'bold'), width=10).grid(row=0, column=3, padx=5, pady=5)

# Fächer dynamisch generieren (Jetzt mit tk.Label statt tk.Entry)
for index, fach in enumerate(faecher_liste):
    prioritaet = index + 1
    gewicht = (anzahl_faecher + 1) - prioritaet
    row_idx = index + 1

    # Spalte 0: P1, P2...
    tk.Label(tabelle_frame, text=f"P{prioritaet}", font=('Arial', 11)).grid(row=row_idx, column=0, padx=5, pady=3)

    # Spalte 1: Fachname
    tk.Label(tabelle_frame, text=fach["name"], font=('Arial', 11, 'bold'), anchor="w").grid(row=row_idx, column=1,
                                                                                            padx=5, pady=3, sticky="w")

    # Spalte 2: Wert als festes Label (nicht mehr veränderbar)
    lbl_wert = tk.Label(tabelle_frame, text=str(fach.get("wert", 0)), font=('Arial', 11), width=5, relief="groove",
                        bg="white")
    lbl_wert.grid(row=row_idx, column=2, padx=5, pady=3)

    # Spalte 3: Gewicht
    tk.Label(tabelle_frame, text=str(gewicht), font=('Arial', 11)).grid(row=row_idx, column=3, padx=5, pady=3)

# LIVE ANZEIGE DIREKT GANZ UNTEN
lbl_live_gesamt_balance = tk.Label(
    genaubalance_frame,
    text=f"Aktuelle Gesamtbalance: {gesamt_balance:.2f} Punkte",
    font=('Arial', 22, 'bold'),
    fg="green",
    bg="white",
    relief="groove",
    padx=10,
    pady=5
)


lbl_live_gesamt_balance = tk.Label(
    main_frame,
    text=f"Aktuelle Gesamtbalance: {gesamt_balance:.2f} Punkte",
    font=('Arial', 22, 'bold'),
    fg="green",
    bg="white",
    relief="groove",
    padx=10,
    pady=5
)
lbl_live_gesamt_balance.pack(pady=15)

# Initiale Berechnung beim Start, damit die richtige Farbe geladen wird
berechne_balance()
# Zurück-Button
btn_back_balance = tk.Button(genaubalance_frame, text='Zurück', font=('Arial', 16), width=20, command=back_to_balance)
btn_back_balance.pack(pady=15, anchor='se')

# ======================
# 5. EXCHANGE FRAME
# ======================
exchange_frame = tk.Frame(fenster)
exchange_frame_label = tk.Label(exchange_frame, image=bg_image)
exchange_frame_label.place(x=0, y=0, relwidth=1, relheight=1)

btn_back_balance = tk.Button(exchange_frame, text='Zurück', font=('Arial', 16), width=20, command=back_to_main)
btn_back_balance.pack(pady=15, anchor='se')
# Получаем список всех названий предметов из твоего списка
# Список названий предметов из твоего списка
fach_namen = [fach["name"] for fach in faecher_liste]

# Выпадающий список 1 (откуда берем балл)
combo_from = ttk.Combobox(exchange_frame, values=fach_namen, state="readonly", font=('Arial', 14), width=25)
combo_from.current(0)
combo_from.pack(pady=5)

# Выпадающий список 2 (куда начисляем)
combo_to = ttk.Combobox(exchange_frame, values=fach_namen, state="readonly", font=('Arial', 14), width=25)
combo_to.current(len(fach_namen) - 1)
combo_to.pack(pady=5)

# Текст для вывода результата (ошибка или успех)
lbl_exchange_status = tk.Label(exchange_frame, text="", font=('Arial', 14), bg="white")
lbl_exchange_status.pack(pady=10)

# Кнопка запуска обмена
btn_do_exchange = tk.Button(exchange_frame, text="Exchange", font=('Arial', 16), command=execute_custom_exchange)
btn_do_exchange.pack(pady=10)

# --- Поле ввода для количества баллов ---
# --- Поле ввода для количества баллов ---
lbl_points_title = tk.Label(exchange_frame, text="Anzahl der Punkte zum Tauschen:", font=('Arial', 14), bg="white")
lbl_points_title.pack(pady=(10, 2))

entry_points = tk.Entry(exchange_frame, font=('Arial', 14), width=10, justify="center")
entry_points.insert(0, "1")
entry_points.pack(pady=5)



lose_frame = tk.Frame(fenster)
# Чтобы фрейм был виден, его нужно упаковать (pack или grid)

bg_label_balance = tk.Label(lose_frame, image=bg_image)
bg_label_balance.place(x=0, y=0, relwidth=1, relheight=1)

lose_frame_settings = tk.Label(lose_frame, text="Wir haben passende Karrieren für dich gefunden", font=('Arial', 50, 'bold'))
lose_frame_settings.pack(pady=0)

# 1. Открываем и масштабируем изображение
original_bild = Image.open("1.png")
skaliertes_bild = original_bild.resize((600, 800))
tk_bild = ImageTk.PhotoImage(skaliertes_bild)

# 2. СОЗДАЕМ LABEL ДЛЯ ВЫВОДА КАРТИНКИ
bild_label = tk.Label(lose_frame, image=tk_bild)
bild_label.pack(pady=10)

# 3. КРИТИЧЕСКИЙ ШАГ: Сохраняем ссылку на изображение, чтобы Python его не удалил
bild_label.image = tk_bild

# Кнопка под картинкой
quit_btn = tk.Button(lose_frame, text='Bewerben', font=('Arial', 16), width=20, command=fenster.quit)
quit_btn.pack(pady=15)



win_frame = tk.Frame(fenster)
# Чтобы фрейм был виден, его нужно упаковать (pack или grid)

bg_label_balance = tk.Label(win_frame, image=bg_image)
bg_label_balance.place(x=0, y=0, relwidth=1, relheight=1)

lose_frame_settings = tk.Label(win_frame, text="Viel Erfolg in der Zukunft", font=('Arial', 50, 'bold'))
lose_frame_settings.pack(pady=0)


original_bild = Image.open("1.png")
skaliertes_bild = original_bild.resize((600, 800))
tk_bild = ImageTk.PhotoImage(skaliertes_bild)

# 2. СОЗДАЕМ LABEL ДЛЯ ВЫВОДА КАРТИНКИ
bild_label = tk.Label(lose_frame, image=tk_bild)
bild_label.pack(pady=10)

# 3. КРИТИЧЕСКИЙ ШАГ: Сохраняем ссылку на изображение, чтобы Python его не удалил
bild_label.image = tk_bild

win_quit_btn = tk.Button(win_frame, text='Los gehen', font=('Arial', 16), width=20, command=fenster.quit)
win_quit_btn.pack(pady=15)

original_bild = Image.open("2.jpg")
skaliertes_bild = original_bild.resize((600, 800))
tk_bild = ImageTk.PhotoImage(skaliertes_bild)

# 2. СОЗДАЕМ LABEL ДЛЯ ВЫВОДА КАРТИНКИ
bild_label = tk.Label(win_frame, image=tk_bild)
bild_label.pack(pady=10)

# 3. КРИТИЧЕСКИЙ ШАГ: Сохраняем ссылку на изображение, чтобы Python его не удалил
bild_label.image = tk_bild



balance = 1000000
race_running = False
horses = [
    {"name": "Comet", "color": "crimson", "y": 40, "x": 20},
    {"name": "Bolt", "color": "royalblue", "y": 90, "x": 20},
    {"name": "Clover", "color": "forestgreen", "y": 140, "x": 20},
    {"name": "Shadow", "color": "darkorange", "y": 190, "x": 20},
]
horse_frame = tk.Frame(fenster)

bg_horse = tk.Label(horse_frame, image=bg_image)
bg_horse.place(x=0, y=0, relwidth=1, relheight=1)
top = tk.Frame(horse_frame)


balance_lbl = tk.Label(horse_frame, text=f"Balance: ${balance}", font=("Arial", 12, "bold"))
balance_lbl.pack(padx=10)

selected_horse = tk.StringVar(value=horses[0]["name"])
tk.OptionMenu(horse_frame, selected_horse, *[h["name"] for h in horses]).pack(padx=5)

bet_entry = tk.Entry(horse_frame, width=8)
bet_entry.insert(0, "10")
bet_entry.pack(padx=5)

canvas = tk.Canvas(horse_frame, width=800, height=440, bg="palegreen")
canvas.pack(padx=10, pady=5)
FINISH_X = 550
canvas.create_line(FINISH_X, 10, FINISH_X, 230, width=3, dash=(6, 4))

tokens = {}
for h in horses:
    rect = canvas.create_rectangle(h["x"], h["y"], h["x"] + 35, h["y"] + 24, fill=h["color"])
    txt = canvas.create_text(h["x"] + 17, h["y"] + 12, text=h["name"][0], fill="white", font=("Arial", 10, "bold"))
    tokens[h["name"]] = (rect, txt)

status_lbl = tk.Label(horse_frame, text="Pick a horse, enter a bet, and start the race.", font=("Arial", 11))
status_lbl.pack(pady=6)

def reset_horses():
    for h in horses:
        h["x"] = 20
        rect, txt = tokens[h["name"]]
        canvas.coords(rect, h["x"], h["y"], h["x"] + 35, h["y"] + 24)
        canvas.coords(txt, h["x"] + 17, h["y"] + 12)

def step_race():
    global race_running, balance
    for h in horses:
        dx = random.randint(2, 12)
        h["x"] += dx
        rect, txt = tokens[h["name"]]
        canvas.move(rect, dx, 0)
        canvas.move(txt, dx, 0)
        if h["x"] + 35 >= FINISH_X:
            race_running = False
            if h["name"] == selected_horse.get():
                payout = current_bet * 3
                balance += payout
                status_lbl.config(text=f"{h['name']} wins! You won ${payout}!")
            else:
                status_lbl.config(text=f"{h['name']} wins! Better luck next race.")
            balance_lbl.config(text=f"Balance: ${balance}")
            start_btn.config(state=tk.NORMAL)
            return
    if race_running:
        top.after(40, step_race)

def start_race():
    global race_running, balance, current_bet
    if race_running:
        return
    try:
        current_bet = int(bet_entry.get())
    except ValueError:
        status_lbl.config(text="Enter a whole number for your bet.")
        return
    if current_bet <= 0 or current_bet > balance:
        status_lbl.config(text="Bet must be between $1 and your balance.")
        return
    balance -= current_bet
    balance_lbl.config(text=f"Balance: ${balance}")
    reset_horses()
    race_running = True
    start_btn.config(state=tk.DISABLED)
    status_lbl.config(text="And they're off!")
    step_race()

start_btn = tk.Button(horse_frame, text="Start Race", command=start_race)
start_btn.pack(padx=8)

btn_back_balance = tk.Button(horse_frame, text='Zurück', font=('Arial', 16), width=20, command=back_to_play_frame)
btn_back_balance.pack(pady=15, anchor='se')


fenster.mainloop()