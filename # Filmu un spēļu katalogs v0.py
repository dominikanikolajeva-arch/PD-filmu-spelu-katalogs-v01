# Filmu un spēļu katalogs v0.1 (B variants - Tkinter)
# -*- coding: utf-8 -*-
import tkinter as tk
mc= "#EDC7CF" #mans saīsinājums main color
sc ="#EBB7C3" #mans saīsinājums second color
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
    t = ievade_tips.get().strip().capitalize()
    z = ievade_zanrs.get().strip()
    s = ievade_statuss.get().strip().capitalize()

    # 1. Pārbauda, vai nav tukšs
    if n == "" or t == "" or z == "" or s == "":
        kludas_logs.config(text="⚠️ Kļūda: Visiem laukiem jābūt aizpildītiem!")
        return

    # 2. Pārbauda tipu
    if t not in ["Filma", "Spēle", "Seriāls"]:
        kludas_logs.config(text="⚠️ Kļūda: Tipam jābūt 'Filma', 'Spēle' vai 'Seriāls'!")
        return

    # 3. Pārbauda statusu
    if s not in ["Pabeigts", "Plānots", "Iesākts"]:
        kludas_logs.config(text="⚠️ Kļūda: Statusam jābūt 'Pabeigts', 'Plānots' vai 'Iesākts'!")
        return

    # 4. Pārbauda, vai vērtējums ir skaitlis (nevis burts) un ir no 0 līdz 10
    try:
        v = int(ievade_vertejums.get().strip())
        if v < 0 or v > 10:
            kludas_logs.config(text="⚠️ Kļūda: Vērtējumam jābūt no 0 līdz 10!")
            return
    except ValueError:
        kludas_logs.config(text="⚠️ Kļūda: Vērtējumam jābūt skaitlim!")
        return

    katalogs.append({
        "nosaukums": n,
        "tips": t,
        "zanrs": z,
        "vertejums": v,
        "statuss": s
    })

    ievade_nosaukums.delete(0, tk.END)
    ievade_tips.delete(0, tk.END)
    ievade_zanrs.delete(0, tk.END)
    ievade_vertejums.delete(0, tk.END)
    ievade_statuss.delete(0, tk.END)
    ievade_nosaukums.focus() # Pārvieto kursoru atpakaļ uz 1. lodziņu
    atjaunot_sarakstu()

def nospiests_enter(event):
    # Ja visi 5 lodziņi ir aizpildīti, uzreiz pievieno ierakstu
    if (ievade_nosaukums.get().strip() != "" and
        ievade_tips.get().strip() != "" and
        ievade_zanrs.get().strip() != "" and
        ievade_vertejums.get().strip() != "" and
        ievade_statuss.get().strip() != ""):
        pievienot_ierakstu()
        return

    # Ja kāds lodziņš vēl ir tukšs, pārlec uz pirmo tukšo lodziņu
    if ievade_nosaukums.get().strip() == "":
        ievade_nosaukums.focus()
    elif ievade_tips.get().strip() == "":
        ievade_tips.focus()
    elif ievade_zanrs.get().strip() == "":
        ievade_zanrs.focus()
    elif ievade_vertejums.get().strip() == "":
        ievade_vertejums.focus()
    else:
        ievade_statuss.focus()

logs = tk.Tk()
logs.title("Filmu un spēļu katalogs v0.1")
logs.geometry("550x700")
logs.configure(bg=mc)

tk.Label(logs, text="Mans katalogs", font = ("Tahoma", 20, "bold"), bg=mc).pack(pady=(40,40))

saraksta_logs = tk.Listbox(logs, bg=sc,  width=65, height=10, font = ("Tahoma", 10))
saraksta_logs.pack(pady=5)

statistikas_logs = tk.Label(logs, text="", font = ("Tahoma", 10, "bold"), bg=mc, fg="black")
statistikas_logs.pack(pady=5)


ievades_bloks = tk.Frame(logs, bg=sc, padx=15, pady=10)
ievades_bloks.pack(pady=10)

tk.Label(ievades_bloks, text="Nosaukums:", font = ("Arial", 10, "bold"), bg=sc, fg="black").grid(row=0, column=0, sticky="w", pady=4, padx=(0, 10))
ievade_nosaukums = tk.Entry(ievades_bloks, width=25)
ievade_nosaukums.grid(row=0, column=1, pady=4)

tk.Label(ievades_bloks, text="Tips (Filma/Spēle/Seriāls):", font = ("Tahoma", 10, "bold"), bg=sc, fg="black").grid(row=1, column=0, sticky="w", pady=4, padx=(0, 10))
ievade_tips = tk.Entry(ievades_bloks, width=25)
ievade_tips.grid(row=1, column=1, pady=4)

tk.Label(ievades_bloks, text="Žanrs:", font = ("Tahoma", 10, "bold"), bg=sc, fg="black").grid(row=2, column=0, sticky="w", pady=4, padx=(0, 10))
ievade_zanrs = tk.Entry(ievades_bloks, width=25)
ievade_zanrs.grid(row=2, column=1, pady=4)

tk.Label(ievades_bloks, text="Vērtējums (0-10):", font = ("Tahoma", 10, "bold"), bg=sc, fg="black").grid(row=3, column=0, sticky="w", pady=4, padx=(0, 10))
ievade_vertejums = tk.Entry(ievades_bloks, width=25)
ievade_vertejums.grid(row=3, column=1, pady=4)

tk.Label(ievades_bloks, text="Statuss (Pabeigts/Plānots/Iesākts):", font = ("Tahoma", 10, "bold"), bg=sc, fg="black").grid(row=4, column=0, sticky="w", pady=4, padx=(0, 10))
ievade_statuss = tk.Entry(ievades_bloks, width=25)
ievade_statuss.grid(row=4, column=1, pady=4)

ievade_nosaukums.bind("<Return>", nospiests_enter)
ievade_tips.bind("<Return>", nospiests_enter)
ievade_zanrs.bind("<Return>", nospiests_enter)
ievade_vertejums.bind("<Return>", nospiests_enter)
ievade_statuss.bind("<Return>", nospiests_enter)

kludas_logs = tk.Label(logs, text="", font = ("Tahoma", 10, "bold"), bg=mc, fg="darkred")
kludas_logs.pack(pady=5)


tk.Button(logs, text="Pievienot",font = ("Tahoma", 10, "bold"), bg=sc, fg="black", command=pievienot_ierakstu).pack(pady=60)

ievade_nosaukums.focus() # Sākumā kursors uzreiz ir 1. lodziņā
atjaunot_sarakstu()
logs.mainloop()