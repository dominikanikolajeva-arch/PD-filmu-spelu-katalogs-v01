# Filmu un spēļu katalogs v0.3 (B variants - Tkinter)
import tkinter as tk
from tkinter import ttk

mc = "#FFA3B7"  # mans saīsinājums main color
sc = "#BDDA9E"  # mans saīsinājums second color
fonts_tekstam = ("Times New Roman", 11)
fonts_treknraksts = ("Times New Roman", 11, "bold")

katalogs = [
    {"nosaukums": "Interstellar", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 9, "statuss": "Pabeigts"},
    {"nosaukums": "The Witcher 3", "tips": "Spēle", "zanrs": "RPG", "vertejums": 10, "statuss": "Pabeigts"},
    {"nosaukums": "Dune: Part Two", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 0, "statuss": "Plānots"},
    {"nosaukums": "Minecraft", "tips": "Spēle", "zanrs": "Sandbox", "vertejums": 8, "statuss": "Pabeigts"}
]

def aprekinat_statistiku():
    summa = 0
    skaits = 0
    maks = -1
    labakais = ''
    for i in katalogs:
        if i['vertejums'] > 0:
            summa += i['vertejums']
            skaits += 1
            if i['vertejums'] > maks:
                maks = i['vertejums']
                labakais = i['nosaukums']
    if skaits > 0:
        vid = round(summa / skaits, 2)
        statistikas_logs.config(text=f"Vidējais vērtējums: {vid}/10 | Labākais: {labakais} ({maks}/10)")
    else:
        statistikas_logs.config(text="Vidējais vērtējums: nav datu")

def atjaunot_sarakstu():
    saraksta_logs.delete(0, tk.END)
    for ieraksts in katalogs:
        teksts = f"{ieraksts['nosaukums']} ({ieraksts['tips']}) [{ieraksts['zanrs']}] - {ieraksts['vertejums']}/10 | {ieraksts['statuss']}"
        saraksta_logs.insert(tk.END, teksts)
    aprekinat_statistiku()

def pievienot_ierakstu():
    kludas_logs.config(text="")
    n = ievade_nosaukums.get().strip()
    t = tips_combobox.get()
    z = ievade_zanrs.get().strip()
    s = statuss_combobox.get()
    v_teksts = ievade_vertejums.get().strip()

    # 1. Pārbauda nosaukumu -> ja tukšs, pārlec uz nosaukumu
    if n == "":
        kludas_logs.config(text="⚠️ Kļūda: Ievadiet nosaukumu!")
        ievade_nosaukums.focus()
        return

    # 2. Pārbauda žanru -> ja tukšs, pārlec uz žanru
    if z == "":
        kludas_logs.config(text="⚠️ Kļūda: Ievadiet žanru!")
        ievade_zanrs.focus()
        return

    # 3. Pārbauda vērtējumu -> ja tukšs vai kļūdains, pārlec uz vērtējumu
    if v_teksts == "":
        kludas_logs.config(text="⚠️ Kļūda: Ievadiet vērtējumu (0-10)!")
        ievade_vertejums.focus()
        return

    try:
        v = int(v_teksts)
        if v < 0 or v > 10:
            kludas_logs.config(text="⚠️ Kļūda: Vērtējumam jābūt no 0 līdz 10!")
            ievade_vertejums.focus()
            ievade_vertejums.selection_range(0, tk.END)
            return
    except ValueError:
        kludas_logs.config(text="⚠️ Kļūda: Vērtējumam jābūt skaitlim!")
        ievade_vertejums.focus()
        ievade_vertejums.selection_range(0, tk.END)
        return

    # Ja viss pareizi, pievieno ierakstu sarakstam
    katalogs.append({
        "nosaukums": n,
        "tips": t,
        "zanrs": z,
        "vertejums": v,
        "statuss": s
    })

    # Notīra ievades laukus un atgriež sākuma vērtības
    ievade_nosaukums.delete(0, tk.END)
    tips_combobox.set("Filma")
    ievade_zanrs.delete(0, tk.END)
    ievade_vertejums.delete(0, tk.END)
    statuss_combobox.set("Plānots")

    ievade_nosaukums.focus()
    atjaunot_sarakstu()

def nospiests_enter(event):
    pievienot_ierakstu()

logs = tk.Tk()
logs.title("Filmu un spēļu katalogs v0.3")
logs.geometry("580x700")
logs.configure(bg=mc)

# Stils izkrītošajām izvēlnēm, lai arī tajās pareizi rādītos latviešu burti
logs.option_add("*TCombobox*Listbox.font", fonts_tekstam)

tk.Label(logs, text="Mans katalogs", font=("Times New Roman", 30, "bold"), bg=mc).pack(pady=(30, 25))

saraksta_logs = tk.Listbox(logs, bg=sc, width=65, height=10, font=fonts_tekstam)
saraksta_logs.pack(pady=5)

statistikas_logs = tk.Label(logs, text="", font=fonts_treknraksts, bg=mc, fg="black")
statistikas_logs.pack(pady=5)

ievades_bloks = tk.Frame(logs, bg=sc, padx=15, pady=12)
ievades_bloks.pack(pady=10)

# 0. rinda: Nosaukums
tk.Label(ievades_bloks, text="Nosaukums:", font=fonts_treknraksts, bg=sc, fg="black").grid(row=0, column=0, sticky="w", pady=5, padx=(0, 10))
ievade_nosaukums = tk.Entry(ievades_bloks, width=28, font=fonts_tekstam)
ievade_nosaukums.grid(row=0, column=1, pady=5)

# 1. rinda: Tips (Combobox)
tk.Label(ievades_bloks, text="Tips:", font=fonts_treknraksts, bg=sc, fg="black").grid(row=1, column=0, sticky="w", pady=5, padx=(0, 10))
tips_combobox = ttk.Combobox(
    ievades_bloks,
    values=["Filma", "Spēle", "Seriāls"],
    state="readonly",
    width=26,
    font=fonts_tekstam
)
tips_combobox.set("Filma")
tips_combobox.grid(row=1, column=1, sticky="w", pady=5)

# 2. rinda: Žanrs
tk.Label(ievades_bloks, text="Žanrs:", font=fonts_treknraksts, bg=sc, fg="black").grid(row=2, column=0, sticky="w", pady=5, padx=(0, 10))
ievade_zanrs = tk.Entry(ievades_bloks, width=28, font=fonts_tekstam)
ievade_zanrs.grid(row=2, column=1, pady=5)

# 3. rinda: Vērtējums
tk.Label(ievades_bloks, text="Vērtējums (0-10):", font=fonts_treknraksts, bg=sc, fg="black").grid(row=3, column=0, sticky="w", pady=5, padx=(0, 10))
ievade_vertejums = tk.Entry(ievades_bloks, width=28, font=fonts_tekstam)
ievade_vertejums.grid(row=3, column=1, pady=5)

# 4. rinda: Statuss (Combobox)
tk.Label(ievades_bloks, text="Statuss:", font=fonts_treknraksts, bg=sc, fg="black").grid(row=4, column=0, sticky="w", pady=5, padx=(0, 10))
statuss_combobox = ttk.Combobox(
    ievades_bloks,
    values=["Plānots", "Iesākts", "Pabeigts"],
    state="readonly",
    width=26,
    font=fonts_tekstam
)
statuss_combobox.set("Plānots")
statuss_combobox.grid(row=4, column=1, sticky="w", pady=5)

# Enter taustiņa piesaiste visiem laukiem
ievade_nosaukums.bind("<Return>", nospiests_enter)
tips_combobox.bind("<Return>", nospiests_enter)
ievade_zanrs.bind("<Return>", nospiests_enter)
ievade_vertejums.bind("<Return>", nospiests_enter)
statuss_combobox.bind("<Return>", nospiests_enter)

kludas_logs = tk.Label(logs, text="", font=fonts_treknraksts, bg=mc, fg="darkred")
kludas_logs.pack(pady=5)

tk.Button(logs, text="Pievienot", font=fonts_treknraksts, bg=sc, fg="black", command=pievienot_ierakstu, padx=15, pady=4).pack(pady=25)

ievade_nosaukums.focus()
atjaunot_sarakstu()
logs.mainloop()

