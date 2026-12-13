
import tkinter as tk


def kuva_retsept(valitud_retsept):
    retsept = valitud_retsept['retsept']

    aken = tk.Tk()
    aken.title("Nutikas retseptiraamat")

    laius = 650
    korgus = 650

    x = (aken.winfo_screenwidth() - laius) // 2
    y = (aken.winfo_screenheight() - korgus) // 2

    aken.geometry(f"{laius}x{korgus}+{x}+{y}")

    aken.lift()
    aken.attributes("-topmost", True)
    aken.after(500, lambda: aken.attributes("-topmost", False))
    aken.focus_force()

    tk.Label(
        aken,
        text=retsept['nimi'],
        font=("Arial", 20, "bold")
    ).pack(pady=10)

    tk.Label(
        aken,
        text=f"Sobivus: {valitud_retsept['protsent']}%",
        font=("Arial", 14),
        fg="green"
    ).pack(pady=5)

    tk.Button(
        aken,
        text="Tagasi retseptide nimekirja",
        command=aken.destroy,
        font=("Arial", 11)
    ).pack(side=tk.BOTTOM, pady=10)

    tekstiraam = tk.Frame(aken)
    tekstiraam.pack(
        fill=tk.BOTH, expand=True, padx=15, pady=10
    )

    kerimisriba = tk.Scrollbar(tekstiraam)
    kerimisriba.pack(side=tk.RIGHT, fill=tk.Y)

    tekst = tk.Text(
        tekstiraam,
        font=("Arial", 12),
        wrap=tk.WORD,
        yscrollcommand=kerimisriba.set,
        padx=10,
        pady=10
    )

    tekst.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

    kerimisriba.config(command=tekst.yview)

    tekst.tag_config("roheline", foreground="green")
    tekst.tag_config("punane", foreground="red")
    tekst.tag_config("pealkiri", font=("Arial", 13, "bold"))

    tekst.insert(
        tk.END,
        "Olemasolevad koostisosad:\n",
        "pealkiri"
    )

    for koostisosa in valitud_retsept['olemasolevad']:
        tekst.insert(tk.END, f"+ {koostisosa}\n", "roheline")

    tekst.insert(
        tk.END,
        "\nPuuduvad koostisosad:\n",
        "pealkiri"
    )

    if len(valitud_retsept['puuduvad']) == 0:
        tekst.insert(
            tk.END,
            "Kõik koostisosad on olemas!\n",
            "roheline"
        )
    else:
        for koostisosa in valitud_retsept['puuduvad']:
            tekst.insert(tk.END, f"- {koostisosa}\n", "punane")

    tekst.insert(
        tk.END,
        "\nValmistamisjuhend:\n",
        "pealkiri"
    )

    for samm_nr, samm in enumerate(retsept['juhend'], 1):
        tekst.insert(tk.END, f"{samm_nr}. {samm}\n")

    tekst.config(state=tk.DISABLED)

    aken.mainloop()
