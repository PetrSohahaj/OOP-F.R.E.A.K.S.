#Frankly, a Really Elaborate and Accurate Kinematic Schematics 
#VAROVÁNÍ: Tento produkt může obsahovat stopové množství vibecodingu
#V tomto scriptu je nadefinováno GUI

import customtkinter as ctk
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import GUIfcn


import numpy as np
import scipy as sp
from scipy.optimize import minimize
import copy
import ClassDef as CD
import matplotlib.pyplot as plt

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

mechanismus = CD.Mechanismus("Mech1")

root = ctk.CTk()

root.geometry("1500x1000")
root.grid_rowconfigure(0, weight=1)
root.grid_columnconfigure(0, weight=1, minsize = 400)
root.grid_columnconfigure(1, weight=1)


plot_frame = ctk.CTkFrame(master = root)
plot_frame.grid(row = 0, column = 1, sticky = "nsew")

figure = Figure(figsize=(10, 7), dpi=100)
ax = figure.add_subplot(111)
canvas = FigureCanvasTkAgg(figure, master=plot_frame)
canvas.get_tk_widget().pack(side="top", fill="both", expand=True)
canvas.draw()

mech_frame = ctk.CTkFrame(master = root)
mech_frame.grid(row = 0, column = 0, sticky = "nsew")
mech_frame.grid_columnconfigure(0, weight=1)
mech_frame.grid_columnconfigure(1, weight=1)
mech_frame.grid_rowconfigure(0, weight = 1)
mech_frame.grid_rowconfigure(1, weight = 1)
mech_frame.propagate(False)

Tělesa_frame = ctk.CTkFrame(master = mech_frame)
Tělesa_frame.grid(row = 0, column = 0, sticky = "nsew")
Tělesa_frame.grid_rowconfigure(0, weight = 1)
Tělesa_frame.grid_rowconfigure(1, weight = 10)
Tělesa_frame.grid_rowconfigure(2, weight = 1)
Tělesa_frame.grid_columnconfigure(0,weight = 1)

Vazby_frame = ctk.CTkFrame(master = mech_frame)
Vazby_frame.grid(row = 0, column = 1, sticky = "nsew")
Vazby_frame.grid_rowconfigure(0, weight = 1)
Vazby_frame.grid_rowconfigure(1, weight = 10)
Vazby_frame.grid_rowconfigure(2, weight = 1)
Vazby_frame.grid_columnconfigure(0,weight = 1)

Rámy_frame = ctk.CTkFrame(master = mech_frame)
Rámy_frame.grid(row = 1,column = 0, sticky = "nsew")
Rámy_frame.grid_rowconfigure(0, weight = 1)
Rámy_frame.grid_rowconfigure(1, weight = 10)
Rámy_frame.grid_rowconfigure(2, weight = 1)
Rámy_frame.grid_columnconfigure(0,weight = 1)

Tlačítka_frame = ctk.CTkFrame(master = mech_frame)
Tlačítka_frame.grid(row = 1, column = 1, sticky = "nsew")
Tlačítka_frame.grid_columnconfigure(0, weight = 1)
Tlačítka_frame.grid_rowconfigure(0, weight = 1)
Tlačítka_frame.grid_rowconfigure(1, weight = 1)
Tlačítka_frame.grid_rowconfigure(2, weight = 1)
Tlačítka_frame.grid_rowconfigure(3, weight = 1)
Tlačítka_frame.grid_rowconfigure(4, weight = 1)
Tlačítka_frame.grid_rowconfigure(5, weight = 1)


def obnova_seznamu():
    for widget in tělesa_seznam.winfo_children():
        widget.destroy()
    for (i, těleso) in enumerate(mechanismus.tělesa):
        ctk.CTkLabel(master = tělesa_seznam, text = těleso.jméno).grid(row = i, column = 0, sticky = "nsew", padx = 10, pady = 5)

    for widget in vazby_seznam.winfo_children():
        widget.destroy()
    for (i,vazba) in enumerate(mechanismus.vazby):
        ctk.CTkLabel(master = vazby_seznam, text = vazba.jméno).grid(row = i, column = 0, sticky = "nsew", padx = 10, pady = 5)

    for widget in rámy_seznam.winfo_children():
        widget.destroy()
    for (i,rám) in enumerate(mechanismus.rámy):
        ctk.CTkLabel(master = rámy_seznam, text = rám.jméno).grid(row = i, column = 0, sticky = "nsew", padx = 10, pady = 5)
    

    for widget in požadavky_seznam.winfo_children():
        widget.destroy()

    ctk.CTkLabel(master = požadavky_seznam, text = "Objekt").grid(row=0, column = 0, sticky = "nsew",padx = 10, pady = 10)
    ctk.CTkLabel(master = požadavky_seznam, text = "Typ").grid(row = 0, column = 1, sticky = "nsew",padx = 10, pady = 10)
    ctk.CTkLabel(master = požadavky_seznam, text = "Hodnota").grid(row = 0, column = 2, sticky = "nsew",padx = 10, pady = 10)
    for (i,požadavek) in enumerate(mechanismus.fixace):
        if požadavek.__class__.__name__ == "FixaceAbs":
            jméno = požadavek.jméno_tělesa
            typ = požadavek.souřadnice
            hodnota = požadavek.poloha

        if požadavek.__class__.__name__ == "FixaceRel":
            jméno = požadavek.jméno_vazby
            hodnota = požadavek.poloha
            for (j,vazba) in enumerate(mechanismus.vazby):
                if vazba.jméno == požadavek.jméno_vazby:
                    if vazba.__class__.__name__ == "RotačníVazba":
                        typ = "delta fi"
                    elif vazba.__class__.__name__ == "PosuvnáVazba":
                        typ = "s"
                    
        ctk.CTkLabel(master = požadavky_seznam, text = jméno).grid(row = i+1, column = 0, sticky = "nsew", padx = 10, pady = 5)
        ctk.CTkLabel(master = požadavky_seznam, text = typ).grid(row = i+1, column = 1, sticky = "nsew", padx = 10, pady = 5)
        ctk.CTkLabel(master = požadavky_seznam, text = hodnota).grid(row = i+1, column = 2, sticky = "nsew", padx = 10, pady = 5)

   
    

def kresli_mechanismus():
    mechanismus.TopologickáAnalýza()
    if len(mechanismus.cile) + len(mechanismus.fixace)>0:
        mechanismus.NajdiPolohu()
    else:
        mechanismus.NarovnejSe()
    mechanismus.Kresli(ax)
    canvas.draw_idle()


ctk.CTkLabel(master = Tělesa_frame, text = "Tělesa").grid(row = 0, column = 0, sticky = "nsew", padx = 10, pady = 5)
tělesa_seznam = ctk.CTkScrollableFrame(master = Tělesa_frame, width = 150, height = 300)
tělesa_seznam.grid(row = 1, column = 0, sticky = "nsew", padx = 10, pady = 5)
pridej_teleso_button = ctk.CTkButton(master=Tělesa_frame, text="Přidej těleso", command= lambda: GUIfcn.formular_telesa(mechanismus,root,obnova_seznamu))
pridej_teleso_button.grid(row=2, column=0, sticky="nsew", padx=10, pady=5)

ctk.CTkLabel(master = Vazby_frame, text = "Vazby").grid(row = 0, column = 0, sticky = "nsew", padx = 10, pady = 5)
vazby_seznam = ctk.CTkScrollableFrame(master = Vazby_frame, width = 150, height = 300)
vazby_seznam.grid(row = 1, column = 0, sticky = "nsew", padx = 10, pady = 5)
pridej_vazbu_button = ctk.CTkButton(master = Vazby_frame, text = "Přidej vazbu", command = lambda: GUIfcn.formular_vazby(mechanismus,root,obnova_seznamu))
pridej_vazbu_button.grid(row = 2, column = 0, sticky = "nsew", padx = 10, pady = 5)

ctk.CTkLabel(master = Rámy_frame, text = "Rámy").grid(row = 0, column = 0, sticky = "nsew", padx = 10 ,pady = 5)
rámy_seznam = ctk.CTkScrollableFrame(master = Rámy_frame, width = 150, height = 300)
rámy_seznam.grid(row = 1, column = 0, sticky = "nsew", padx = 10, pady = 5)
pridej_rám_button = ctk.CTkButton(master = Rámy_frame, text = "Přidej rám", command = lambda: GUIfcn.formular_ramu(mechanismus,root,obnova_seznamu))
pridej_rám_button.grid(row = 2, column = 0, sticky = "nsew", padx = 10, pady = 5)

ctk.CTkLabel(master = Tlačítka_frame, text = "Požadavky").grid(row = 0, column = 0, sticky = "nsew", padx = 10 ,pady = 5)
požadavky_seznam = ctk.CTkScrollableFrame(master = Tlačítka_frame, width = 150, height = 150)
požadavky_seznam.grid(row = 1, column = 0, sticky = "nsew", padx = 10, pady = 5)
pridej_požadavek_button = ctk.CTkButton(master = Tlačítka_frame, text = "Přidej požadavek", command = lambda: GUIfcn.formular_pozadavku(mechanismus,root,obnova_seznamu))
pridej_požadavek_button.grid(row = 2, column = 0, sticky = "nsew", padx = 10, pady = 5)


Kresli = ctk.CTkButton(master = Tlačítka_frame, text = "Kresli", fg_color = "green", command = kresli_mechanismus)
Kresli.grid(row = 3, column = 0, sticky = "nsew", padx = 10, pady = 5)

Smaž = ctk.CTkButton(master = Tlačítka_frame, text = "Smaž", fg_color = "red", command = lambda: GUIfcn.formular_smaz(mechanismus, root, obnova_seznamu))
Smaž.grid(row = 4, column = 0, sticky = "nsew",padx = 10, pady = 5)

root.mainloop()