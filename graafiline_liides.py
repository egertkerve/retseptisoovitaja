import tkinter as tk

taust = "#f4f7f2"
tekst = "#263b2d"
roheline = "#38734b"

def kuva_retsept(valitud_retsept):
    retsept = valitud_retsept['retsept']

    aken = tk.Toplevel()
    aken.title(retsept['nimi'])
    aken.geometry("700x700")
    aken.configure(bg=taust)

    tk.Label(
        aken,
        text=retsept['nimi'],
        font=("Arial", 18, "bold"),
        bg=taust,
        fg=tekst,
    ).pack(pady=15)

    tk.Label(
        aken,
        text=f"Sobivus: {valitud_retsept['protsent']}%",
        font=("Arial", 12, "bold"),
        fg="white",
        bg=roheline,
    ).pack()

    tk.Label(
        aken,
        text="Olemasolevad koostisosad:",
        font=("Arial", 12, "bold"),
        bg=taust,
        fg=tekst,
    ).pack(anchor="w", padx=20, pady=(20, 5))

    for koostisosa in valitud_retsept['olemasolevad']:
        tk.Label(
            aken,
            text="✓ " + koostisosa,
            bg=taust,
            fg=tekst,
        ).pack(anchor="w", padx=30)

    tk.Label(
        aken,
        text="Puuduvad koostisosad:",
        font=("Arial", 12, "bold"),
        bg=taust,
        fg=tekst,
    ).pack(anchor="w", padx=20, pady=(15, 5))

    for koostisosa in valitud_retsept['puuduvad']:
        tk.Label(
            aken,
            text="• " + koostisosa,
            bg=taust,
            fg=tekst,
        ).pack(anchor="w", padx=30)

    tk.Label(
        aken,
        text="Valmistamine:",
        font=("Arial", 12, "bold"),
        bg=taust,
        fg=tekst,
    ).pack(anchor="w", padx=20, pady=(15, 5))

    valmistamine = retsept['juhend']

    for samm in valmistamine:
        tk.Message(
            aken,
            text=samm,
            width=650,
            bg=taust,
            fg=tekst,
            font=("Arial", 10),
            justify="left"
        ).pack(anchor="w", padx=20, pady=5)