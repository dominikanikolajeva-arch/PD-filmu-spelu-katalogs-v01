# Filmu un spēļu katalogs v0.1 (B variants - Tkinter)
import tkinter as tk
mc= "#EDC7CF"
katalogs = [
    {"nosaukums": "Interstellar", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 9, "statuss": "Pabeigts"},
    {"nosaukums": "The Witcher 3", "tips": "Spēle", "zanrs": "RPG", "vertejums": 10, "statuss": "Pabeigts"},
    {"nosaukums": "Dune: Part Two", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 0, "statuss": "Plānots"},
    {"nosaukums": "Minecraft", "tips": "Spēle", "zanrs": "Sandbox", "vertejums": 8, "statuss": "Pabeigts"}
]

def atjaunot_sarakstu():
    saraksta_logs.delete(0, tk.END)
    for ieraksts in katalogs:
        teksts = f"{ieraksts['nosaukums']} ({ieraksts['tips']}) - {ieraksts['vertejums']}/10"
        saraksta_logs.insert(tk.END, teksts)

def pievienot_ierakstu():
    n = ievade_nosaukums.get()
    t = ievade_tips.get()
    z = ievade_zanrs.get()
    v = int(ievade_vertejums.get())
    s = ievade_statuss.get()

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
logs.geometry("550x1000")
logs.configure(bg=mc)

tk.Label(logs, text="Mans katalogs", font = ("Tahoma", 20, "bold"), bg=mc).pack(pady=(15,5))

saraksta_logs = tk.Listbox(logs,  width=58, height=8, bg=mc)
saraksta_logs.pack(pady=5)

ievades_bloks = tk.Frame(logs, bg="#3a3d5c", padx=15, pady=10)
ievades_bloks.pack(pady=10)

tk.Label(ievades_bloks, text="Nosaukums:", font = ("Tahoma", 10), bg="#3a3d5c").grid(row=0, column=0, sticky="w", pady=3)
ievade_nosaukums = tk.Entry(ievades_bloks)
ievade_nosaukums.grid(row=0, column=1, pady=3)

tk.Label(ievades_bloks, text="Tips (Filma/Spēle):", font = ("Tahoma", 10), bg="#3a3d5c").grid(row=1, column=0, sticky="w", pady=3)
ievade_tips = tk.Entry(ievades_bloks)
ievade_tips.grid(row=1, column=1, pady=3)

tk.Label(logs, text="Žanrs:", font = ("Tahoma", 10), bg=mc).grid(row=2, column=1, sticky="w", pady=3)
ievade_zanrs = tk.Entry(logs)
ievade_zanrs.grid(row=2, column=1, pady=3)

tk.Label(logs, text="Vērtējums (0-10):", font = ("Tahoma", 10), bg=mc).grid(row=3, column=1, sticky="w", pady=3)
ievade_vertejums = tk.Entry(logs)
ievade_vertejums.grid(row=3, column=1, pady=3)

tk.Label(logs, text="Statuss (Pabeigts/Plānots):", font = ("Tahoma", 10), bg=mc).grid(row=4, column=1, sticky="w", pady=3)
ievade_statuss = tk.Entry(logs)
ievade_statuss.grid(row=4, column=1, pady=3)

tk.Button(logs, text="Pievienot", command=pievienot_ierakstu).pack(pady=10)

atjaunot_sarakstu()
logs.mainloop()