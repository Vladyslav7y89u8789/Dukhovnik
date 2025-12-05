import random
import tkinter as tk
from tkinter import messagebox, scrolledtext
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

def spracuj():
    try:
        N = int(entry_N.get())
        A = float(entry_A.get())
        B = float(entry_B.get())
    except:
        messagebox.showerror("Chyba", "Zlé vstupné údaje")
        return

    if N <= 0 or A > B:
        messagebox.showerror("Chyba", "N musí byť > 0 a A <= B")
        return

    cisla = [random.uniform(A, B) for _ in range(N)]
    zaokruhlene = [round(x) for x in cisla]

    zaporne = sum(1 for x in zaokruhlene if x < 0)
    nuly = sum(1 for x in zaokruhlene if x == 0)
    kladne = sum(1 for x in zaokruhlene if x > 0)

    text.delete("1.0", tk.END)
    for i in range(len(zaokruhlene)):
        text.insert(tk.END, f"{cisla[i]:.4f} -> {zaokruhlene[i]}\n")

    label_vysledok.config(text=f"Záporné: {zaporne}  Nuly: {nuly}  Kladné: {kladne}")

    ax1.clear()
    ax1.hist(zaokruhlene, bins=20)

    ax2.clear()
    ax2.bar(["Záporné", "Nuly", "Kladné"], [zaporne, nuly, kladne])

    canvas.draw()

okno = tk.Tk()
okno.title("Generátor čísel")

frame = tk.Frame(okno)
frame.pack(padx=10, pady=10)

tk.Label(frame, text="N").grid(row=0, column=0)
entry_N = tk.Entry(frame)
entry_N.grid(row=0, column=1)

tk.Label(frame, text="A").grid(row=1, column=0)
entry_A = tk.Entry(frame)
entry_A.grid(row=1, column=1)

tk.Label(frame, text="B").grid(row=2, column=0)
entry_B = tk.Entry(frame)
entry_B.grid(row=2, column=1)

btn = tk.Button(frame, text="Generuj", command=spracuj)
btn.grid(row=3, column=0, columnspan=2, pady=5)

text = scrolledtext.ScrolledText(okno, width=40, height=10)
text.pack(padx=10)

label_vysledok = tk.Label(okno, text="Výsledok:")
label_vysledok.pack()

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7, 3))
canvas = FigureCanvasTkAgg(fig, master=okno)
canvas.get_tk_widget().pack()

okno.mainloop()
