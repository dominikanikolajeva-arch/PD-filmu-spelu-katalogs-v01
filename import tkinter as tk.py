import tkinter as tk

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
logs.geometry("500x400")
logs.configure(bg="#2b2d42")  # Loga fona krāsa

# Virsraksts
tk.Label(logs, text="Filmu un spēļu katalogs", font=("Tahoma", 16, "bold"), bg="#2b2d42", fg="#edf2f4").pack(pady=(15, 10))

# Saraksts
saraksta_logs = tk.Listbox(logs, width=58, height=8, bg="#edf2f4", fg="#2b2d42")
saraksta_logs.pack(pady=5)

# Frame bloks ar .grid() izkārtojumu ievades laukiem
ievades_bloks = tk.Frame(logs, bg="#3a3d5c", padx=15, pady=10)
ievades_bloks.pack(pady=10)

tk.Label(ievades_bloks, text="Nosaukums:", bg="#3a3d5c", fg="#edf2f4").grid(row=0, column=0, sticky="w", pady=3)
ievade_nosaukums = tk.Entry(ievades_bloks)
ievade_nosaukums.grid(row=0, column=1, padx=(5, 15), pady=3)

tk.Label(ievades_bloks, text="Tips (Filma/Spēle):", bg="#3a3d5c", fg="#edf2f4").grid(row=0, column=2, sticky="w", pady=3)
ievade_tips = tk.Entry(ievades_bloks)
ievade_tips.grid(row=0, column=3, pady=3)

tk.Label(ievades_bloks, text="Žanrs:", bg="#3a3d5c", fg="#edf2f4").grid(row=1, column=0, sticky="w", pady=3)
ievade_zanrs = tk.Entry(ievades_bloks)
ievade_zanrs.grid(row=1, column=1, padx=(5, 15), pady=3)

tk.Label(ievades_bloks, text="Vērtējums (0-10):", bg="#3a3d5c", fg="#edf2f4").grid(row=1, column=2, sticky="w", pady=3)
ievade_vertejums = tk.Entry(ievades_bloks)
ievade_vertejums.grid(row=1, column=3, pady=3)

tk.Label(ievades_bloks, text="Statuss (Pabeigts/Plānots):", bg="#3a3d5c", fg="#edf2f4").grid(row=2, column=0, sticky="w", pady=3)
ievade_statuss = tk.Entry(ievades_bloks)
ievade_statuss.grid(row=2, column=1, padx=(5, 15), pady=3)

tk.Button(ievades_bloks, text="Pievienot", command=pievienot_ierakstu, bg="#ef233c", fg="white", font=("Tahoma", 9, "bold")).grid(row=2, column=2, columnspan=2, sticky="ew", pady=3)

atjaunot_sarakstu()
logs.mainloop()
