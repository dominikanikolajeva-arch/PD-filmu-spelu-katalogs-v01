# Filmu un spēļu katalogs v0.1 (B variants - Tkinter)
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
    n = ievade_nosaukums.get()
    t = ievade_tips.get()
    z = ievade_zanrs.get()
    v = int(ievade_vertejums.get())
    s = ievade_statuss.get()

    # Pārbauda, vai vērtējums ir skaitlis, ja nav, ieliek 0
    try:
        v = int(ievade_vertejums.get())
    except ValueError:
        v = 0
    # Ierobežo vērtējumu intervālā no 0 līdz 10
    if v > 10:
        v = 10
    elif v < 0:
        v = 0

    if n.strip() == "":  # Neļauj pievienot ierakstu bez nosaukuma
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
    atjaunot_sarakstu()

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

tk.Label(ievades_bloks, text="Nosaukums:", font = ("Tahoma", 10, "bold"), bg=sc, fg="black").grid(row=0, column=0, sticky="w", pady=4, padx=(0, 10))
ievade_nosaukums = tk.Entry(ievades_bloks, width=25)
ievade_nosaukums.grid(row=0, column=1, pady=4)

tk.Label(ievades_bloks, text="Tips (Filma/Spēle):", font = ("Tahoma", 10, "bold"), bg=sc, fg="black").grid(row=1, column=0, sticky="w", pady=4, padx=(0, 10))
ievade_tips = tk.Entry(ievades_bloks, width=25)
ievade_tips.grid(row=1, column=1, pady=4)

tk.Label(ievades_bloks, text="Žanrs:", font = ("Tahoma", 10, "bold"), bg=sc, fg="black").grid(row=2, column=0, sticky="w", pady=4, padx=(0, 10))
ievade_zanrs = tk.Entry(ievades_bloks, width=25)
ievade_zanrs.grid(row=2, column=1, pady=4)

tk.Label(ievades_bloks, text="Vērtējums (0-10):", font = ("Tahoma", 10, "bold"), bg=sc, fg="black").grid(row=3, column=0, sticky="w", pady=4, padx=(0, 10))
ievade_vertejums = tk.Entry(ievades_bloks, width=25)
ievade_vertejums.grid(row=3, column=1, pady=4)

tk.Label(ievades_bloks, text="Statuss (Pabeigts/Plānots):", font = ("Tahoma", 10, "bold"), bg=sc, fg="black").grid(row=4, column=0, sticky="w", pady=4, padx=(0, 10))
ievade_statuss = tk.Entry(ievades_bloks, width=25)
ievade_statuss.grid(row=4, column=1, pady=4)

tk.Button(logs, text="Pievienot",font = ("Tahoma", 10, "bold"), bg=sc, fg="black", command=pievienot_ierakstu).pack(pady=60)

atjaunot_sarakstu()
logs.mainloop()