
"""
PROJEKT: Nutikas Külmkapiraamat / Retseptisoovitaja
AUTORID: Martin Saar ja Egert Kerve
KIRJELDUS: Programm otsib kasutaja sisestatud koostisosade põhjal sobivaid
retsepte ja kuvab neid sobivusprotsendi järgi pingerivis. Vesi, sool ja pipar
loetakse alati olemasolevaks.

KÄIVITAMINE:
1. Pane fail retseptid.json samasse kausta selle failiga.
2. Käivita programm käsuga: python retseptisoovitaja.py
"""

import json
import tkinter as tk
from tkinter import messagebox
from graafiline_liides import kuva_retsept

taust = "#f4f7f2"
tekst = "#263b2d"
roheline = "#38734b"


def loe_retseptid(failinimi):
    """Loeb JSON-failist retseptide andmebaasi."""

    with open(failinimi, "r", encoding="utf-8") as fail:
        retseptid = json.load(fail)

    return retseptid


def leia_protsent(retsept):
    """Tagastab retsepti sobivusprotsendi sorteerimiseks."""

    return retsept['protsent']

def sobivad_retseptid(retseptid, toiduained):
    """Leiab sobivad retseptid ja järjestab need sobivusprotsendi järgi."""

    alati_olemas = {'vesi', 'sool', 'pipar'}

    sobilikud_retseptid = []

    for retsept in retseptid:
        koostisosad = retsept.get('koostisosad')
        sobivad = 0
        kasutaja_sobivad = 0
        olemasolevad = []
        puuduvad = []

        for koostisosa_rida in koostisosad:
            koostisosa = koostisosa_rida.split('–')[0].strip().lower()

            if koostisosa in toiduained:
                sobivad += 1
                kasutaja_sobivad += 1
                olemasolevad.append(koostisosa_rida)

            elif koostisosa in alati_olemas:
                sobivad += 1
                olemasolevad.append(koostisosa_rida)

            else:
                puuduvad.append(koostisosa_rida)

        sobivusprotsent = round(sobivad / len(koostisosad) * 100, 1)

        if kasutaja_sobivad > 0:
            sobilikud_retseptid.append({
                'retsept': retsept,
                'protsent': sobivusprotsent,
                'olemasolevad': olemasolevad,
                'puuduvad': puuduvad
            })

    sobilikud_retseptid.sort(key=leia_protsent, reverse=True)

    return sobilikud_retseptid


def main():
    """Programmi graafiline kasutajaliides."""

    retseptid = loe_retseptid("retseptid.json")

    aken = tk.Tk()
    aken.title("Retseptiraamat")
    aken.state("zoomed")
    aken.configure(bg=taust)

    toiduained = []

    tk.Label(
        aken,
        text="Retseptiraamat",
        font=("Arial", 22, "bold"),
        bg=taust,
        fg=roheline
    ).pack(pady=20)

    tk.Label(
        aken,
        text="Sisesta toiduained, mis sul kodus olemas on:",
        font=("Arial", 12),
        bg=taust,
        fg=tekst
    ).pack()

    sisestus = tk.Entry(
        aken,
        font=("Arial", 12),
        width=30,
        bg="white",
        fg=tekst,
        insertbackground=tekst
    )
    sisestus.pack(pady=10)

    nimekiri = tk.Listbox(
        aken,
        font=("Arial", 11),
        height=6,
        width=40,
        bg="white",
        fg=tekst,
        selectbackground=roheline,
        selectforeground="white"
    )
    nimekiri.pack(pady=5)

    def lisa_toiduaine():
        toiduaine = sisestus.get().strip().lower()

        if toiduaine and toiduaine not in toiduained:
            toiduained.append(toiduaine)
            nimekiri.insert(tk.END, toiduaine)

        sisestus.delete(0, tk.END)

    sisestus.bind("<Return>", lambda event: lisa_toiduaine())
    
    def eemalda_toiduaine():
        valik = nimekiri.curselection()

        if valik:
            indeks = valik[0]
            nimekiri.delete(indeks)
            toiduained.pop(indeks)

    nupud = tk.Frame(aken, bg=taust)
    nupud.pack(pady=5)

    tk.Label(
        nupud,
        text="Lisa",
        width=12,
        bg="#d4e8d5",
        fg=tekst,
        font=("Arial", 11),
        pady=5
    ).pack(side=tk.LEFT, padx=5)

    lisa_nupp = nupud.winfo_children()[-1]
    lisa_nupp.bind("<Button-1>", lambda event: lisa_toiduaine())

    tk.Label(
        nupud,
        text="Eemalda",
        width=12,
        bg="#f0dada",
        fg=tekst,
        font=("Arial", 11),
        pady=5
    ).pack(side=tk.LEFT, padx=5)

    eemalda_nupp = nupud.winfo_children()[-1]
    eemalda_nupp.bind("<Button-1>", lambda event: eemalda_toiduaine())

    tulemused = tk.Listbox(
        aken,
        font=("Arial", 11),
        height=13,
        width=75,
        bg="white",
        fg=tekst,
        selectbackground=roheline,
        selectforeground="white"
    )
    tulemused.pack(pady=15)

    leitud_retseptid = []

    def otsi_retsepte():
        nonlocal leitud_retseptid

        tulemused.delete(0, tk.END)

        if not toiduained:
            messagebox.showwarning(
                "Puuduvad toiduained",
                "Sisesta kõigepealt vähemalt üks toiduaine."
            )
            return

        leitud_retseptid = sobivad_retseptid(retseptid, toiduained)

        if not leitud_retseptid:
            tulemused.insert(tk.END, "Sobivaid retsepte ei leitud.")
            return

        for i, üksus in enumerate(leitud_retseptid):
            nimi = üksus['retsept']['nimi']
            protsent = üksus['protsent']

            tulemused.insert(
                tk.END,
                f"{i + 1}. {nimi} — {protsent}%"
            )

    def ava_retsept(event):
        valik = tulemused.curselection()

        if valik:
            indeks = valik[0]

            if indeks < len(leitud_retseptid):
                kuva_retsept(leitud_retseptid[indeks])

    tulemused.bind("<Double-Button-1>", ava_retsept)

    otsingu_nupp = tk.Label(
        aken,
        text="🔍  OTSI RETSEPTE",
        font=("Arial", 15, "bold"),
        bg="#1b5e20",
        fg="white",
        padx=35,
        pady=14,
        cursor="hand2"
    )

    otsingu_nupp.pack(pady=12)
    otsingu_nupp.bind("<Button-1>", lambda event: otsi_retsepte())

    tk.Label(
        aken,
        text="Retsepti avamiseks tee sellel topeltklõps.",
        bg=taust,
        fg=tekst
    ).pack()

    aken.mainloop()



if __name__ == "__main__":
    main()
