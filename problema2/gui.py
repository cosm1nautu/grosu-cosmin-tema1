import tkinter as tk
import matplotlib
matplotlib.use("TkAgg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk

from plot_data import citeste_date, grafic_toate, grafic_primele, grafic_ultimele

df = citeste_date()
canvas = None
toolbar = None


def arata(functie_grafic):
    global canvas, toolbar
    # stergem graficul vechi
    if canvas is not None:
        canvas.get_tk_widget().destroy()
        toolbar.destroy()
    fig = functie_grafic(df)
    plt.close(fig)  # nu vrem si fereastra separata de la pyplot
    canvas = FigureCanvasTkAgg(fig, master=zona_grafic)
    canvas.draw()
    toolbar = NavigationToolbar2Tk(canvas, zona_grafic)
    canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)


fereastra = tk.Tk()
fereastra.title("Tema - Problema 2 - Grosu Cosmin")
fereastra.geometry("900x650")

butoane = tk.Frame(fereastra)
butoane.pack(side=tk.TOP, pady=5)

tk.Button(butoane, text="Toate valorile",
          command=lambda: arata(grafic_toate)).pack(side=tk.LEFT, padx=5)
tk.Button(butoane, text="Primele X valori",
          command=lambda: arata(grafic_primele)).pack(side=tk.LEFT, padx=5)
tk.Button(butoane, text="Ultimele Y valori",
          command=lambda: arata(grafic_ultimele)).pack(side=tk.LEFT, padx=5)
tk.Button(butoane, text="Iesire", command=fereastra.destroy).pack(side=tk.LEFT, padx=5)

zona_grafic = tk.Frame(fereastra)
zona_grafic.pack(fill=tk.BOTH, expand=True)

arata(grafic_toate)
fereastra.mainloop()
