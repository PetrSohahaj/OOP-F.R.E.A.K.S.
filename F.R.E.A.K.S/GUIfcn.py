#V tomto scriptu jsou definovány funkce tlačítek a vedlejší okna GUI

import customtkinter as ctk
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


import numpy as np
import scipy as sp
from scipy.optimize import minimize
import copy
import ClassDef as CD
import matplotlib.pyplot as plt


def formular_telesa(mechanismus, root,obnova_seznamu):
    okno = ctk.CTkToplevel(root)
    okno.title("Nové těleso")
    okno.geometry("600x300")
    okno.transient(root)
    okno.grab_set()

    okno.grid_columnconfigure(0, weight=1)
    okno.grid_columnconfigure(1, weight=1)
    okno.grid_columnconfigure(2, weight=1)
    okno.grid_rowconfigure(0, weight=1)
    okno.grid_rowconfigure(1, weight=1)
    okno.grid_rowconfigure(2, weight=1)

    def přidej_tyč():
        jméno = vstupy[0].get()
        x = float(vstupy[1].get())
        y = float(vstupy[2].get())
        úhel = float(vstupy[3].get())
        délka = float(vstupy[4].get())
        nová_tyč = CD.Tyč(jméno, np.array([x, y, úhel]), délka)
        mechanismus.Najeb(nová_tyč)
        obnova_seznamu()
        okno.destroy()

    def přidej_objímku():
        jméno = vstupy[0].get()
        x = float(vstupy[1].get())
        y = float(vstupy[2].get())
        úhel = float(vstupy[3].get())
        délka = float(vstupy[4].get())
        šířka = float(vstupy[5].get())
        nová_objímka = CD.Objímka(jméno,np.array([x,y,úhel]),délka,šířka)
        mechanismus.Najeb(nová_objímka)
        obnova_seznamu()
        okno.destroy()

    def přidej_válec():
            jméno = vstupy[0].get()
            x = float(vstupy[1].get())
            y = float(vstupy[2].get())
            úhel = float(vstupy[3].get())
            délka1 = float(vstupy[4].get())
            délka2 = float(vstupy[5].get())
            šířka = float(vstupy[6].get())
            nová_objímka = CD.Válec(jméno,np.array([x,y,úhel]),délka1,délka2,šířka)
            mechanismus.Najeb(nová_objímka)
            obnova_seznamu()
            okno.destroy()
         
    
    parametry = [("Jméno", "Bertík"), ("x", "0.0"), ("y", "0.0"), ("úhel", "0.0"), ("rozměr1", "1.0"), ("rozměr2", "1.0"), ("rozměr3", "1.0")]
    
    vstupy = []
    for i, (label_text, default_value) in enumerate(parametry):
        ctk.CTkLabel(master = okno, text = label_text).grid(row = i, column = 0, sticky = "nsew", padx = 10, pady = 5)
        vstupy.append(ctk.CTkEntry(master = okno, placeholder_text = default_value))
        vstupy[-1].grid(row = i, column = 1, sticky = "nsew", padx = 10, pady = 5)

    TlačítkoTyč = ctk.CTkButton(master = okno, text = "Tyč", command = přidej_tyč)
    TlačítkoTyč.grid(row = 0, column = 2, sticky = "nsew", padx = 10, pady = 5)
    TlačítkoObjímka = ctk.CTkButton(master = okno, text = "Objímka", command = přidej_objímku)
    TlačítkoObjímka.grid(row = 1, column = 2, sticky = "nsew", padx = 10, pady = 5)
    TlačítkoVálec = ctk.CTkButton(master = okno, text = "Válec", command = přidej_válec)
    TlačítkoVálec.grid(row = 2, column = 2, sticky = "nsew", padx = 10, pady = 5)

def formular_vazby(mechanismus,root,obnova_seznamu):
    okno = ctk.CTkToplevel(root)
    okno.title("Nová vazba")
    okno.geometry("600x300")
    okno.transient(root)
    okno.grab_set()

    okno.grid_columnconfigure(0,weight = 3)
    okno.grid_columnconfigure(1,weight = 1)
    okno.grid_rowconfigure(0,weight = 1)

    def PřidejRotační():
        for i in mechanismus.tělesa:
            if i.jméno == Jméno1.get():
                Těleso1 = i
            if i.jméno == Jméno2.get():
                Těleso2 = i
            
        for i in mechanismus.rámy:
            if i.jméno == Jméno1.get():
                Těleso1 = i

        Nová_vazba = CD.RotačníVazba(JménoVazby.get(),Těleso1,Těleso2,np.array([float(Mx.get()),float(My.get())]),np.array([float(Ox.get()),float(Oy.get())]))
        mechanismus.Svaž(Nová_vazba)
        obnova_seznamu()
        okno.destroy()

    def PřidejPosuvnou():
        for i in mechanismus.tělesa:
            if i.jméno == Jméno1.get():
                Těleso1 = i
            if i.jméno == Jméno2.get():
                Těleso2 = i

        for i in mechanismus.rámy:
            if i.jméno == Jméno1.get():
                Těleso1 = i
        
        Nová_vazba = CD.PosuvnáVazba(JménoVazby.get(),Těleso1,Těleso2,np.array([float(Mx.get()),float(My.get())]),np.array([float(Ox.get()),float(Oy.get())]),float(Úhel.get()) )
        mechanismus.Svaž(Nová_vazba)
        obnova_seznamu()
        okno.destroy()

    def PřidejVetknutí():
        for i in mechanismus.tělesa:
            if i.jméno == Jméno1.get():
                Těleso1 = i
            if i.jméno == Jméno2.get():
                Těleso2 = i
        
        for i in mechanismus.rámy:
            if i.jméno == Jméno1.get():
                Těleso1 = i

        Nová_vazba = CD.Vetknutí(JménoVazby.get(),Těleso1,Těleso2,np.array([float(Mx.get()),float(My.get())]),np.array([float(Ox.get()),float(Oy.get())]),deltafi = float(Úhel.get()))
        mechanismus.Svaž(Nová_vazba)
        obnova_seznamu()
        okno.destroy()
        

    Frame1 = ctk.CTkFrame(master = okno)
    Frame1.grid(row = 0,column = 0, sticky = "nsew", padx = 10, pady = 10)
    Frame2 = ctk.CTkFrame(master = okno)
    Frame2.grid(row = 0,column = 1, sticky = "nsew", padx = 10, pady = 10)

    Frame1.grid_columnconfigure(0, weight=1)
    Frame1.grid_rowconfigure(0, weight=1)
    Frame1.grid_rowconfigure(1, weight=1)

    frame1 = ctk.CTkFrame(master = Frame1)
    frame2 = ctk.CTkFrame(master = Frame1)

    
    frame2.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)
    frame1.grid(row=1, column=0, sticky="nsew", padx=10, pady=10)

    frame1.grid_columnconfigure(0, weight=5)
    frame1.grid_columnconfigure(1, weight = 2)
    frame1.grid_columnconfigure(2, weight = 2)
    frame1.grid_rowconfigure(0, weight=1)
    frame1.grid_rowconfigure(1, weight = 1)
    frame1.grid_rowconfigure(2, weight = 1)
    frame1.grid_rowconfigure(3, weight = 1)

    ctk.CTkLabel(master=frame1, text="Těleso 1").grid(row=0, column=1, sticky="nsew", padx=10, pady=10)
    ctk.CTkLabel(master=frame1, text="Těleso 2").grid(row=0, column=2, sticky="nsew", padx=10, pady=10)

    ctk.CTkLabel(master=frame1, text="Jméno").grid(row = 1,column = 0, sticky = "nsew",padx = 10, pady = 10)
    ctk.CTkLabel(master = frame1, text = "Lokální x").grid(row = 2, column = 0, sticky = "nsew",padx = 10, pady = 10)
    ctk.CTkLabel(master = frame1, text = "Lokální y").grid(row = 3, column = 0, sticky = "nsew",padx = 10, pady = 10)

    Jméno1 = ctk.CTkEntry(master = frame1, placeholder_text = "Arnošt")
    Jméno2 = ctk.CTkEntry(master = frame1, placeholder_text = "Bertram")
    Jméno1.grid(row = 1, column = 1, sticky = "nsew")
    Jméno2.grid(row = 1, column = 2, sticky = "nsew")

    Mx = ctk.CTkEntry(master = frame1, placeholder_text = 0.0)
    Mx.grid(row = 2, column = 1, sticky = "nsew")
    My = ctk.CTkEntry(master = frame1, placeholder_text = 0.0)
    My.grid(row = 3, column = 1, sticky = "nsew")
    Ox = ctk.CTkEntry(master = frame1, placeholder_text = 0.0)
    Ox.grid(row = 2, column = 2, sticky = "nsew")
    Oy = ctk.CTkEntry(master = frame1, placeholder_text = 0.0)
    Oy.grid(row = 3, column = 2, sticky = "nsew")

    frame2.grid_columnconfigure(0,weight = 1)
    frame2.grid_columnconfigure(1,weight = 1)
    frame2.grid_rowconfigure(0,weight = 1)
    frame2.grid_rowconfigure(1,weight = 1)

    ctk.CTkLabel(master = frame2, text = "Jméno vazby").grid(row = 0, column = 0, sticky = "nsew")
    ctk.CTkLabel(master = frame2, text = "Úhel").grid(row = 1, column = 0, sticky = "nsew")
    JménoVazby = ctk.CTkEntry(master = frame2, placeholder_text = "Josef")
    JménoVazby.grid(row = 0, column = 1,sticky = "nsew")
    Úhel = ctk.CTkEntry(master = frame2, placeholder_text = 0.0)
    Úhel.grid(row = 1, column = 1, sticky = "nsew")

    Frame2.grid_columnconfigure(0, weight = 1)
    Frame2.grid_rowconfigure(0,weight = 1)
    Frame2.grid_rowconfigure(1,weight = 1)
    Frame2.grid_rowconfigure(2,weight = 1)

    TlačítkoRotační = ctk.CTkButton(master = Frame2, text = "Rotační", command = PřidejRotační)
    TlačítkoPosuvná = ctk.CTkButton(master = Frame2, text = "Posuvná", command = PřidejPosuvnou)
    TlačítkoVetknutí = ctk.CTkButton(master = Frame2, text = "Vetknutí", command = PřidejVetknutí)

    TlačítkoRotační.grid(row=0, column = 0, sticky = "nsew", pady = 5)
    TlačítkoPosuvná.grid(row=1, column = 0, sticky = "nsew", pady = 5)
    TlačítkoVetknutí.grid(row = 2, column = 0, sticky = "nsew", pady = 5)

def formular_ramu(mechanismus,root,obnova_seznamu):
    okno = ctk.CTkToplevel(root)
    okno.title("Nový rám")
    okno.geometry("600x300")
    okno.transient(root)
    okno.grab_set()

    def RotačníRám():
        nový_rám = CD.RámRotace(Jméno.get(),np.array([float(x.get()),float(y.get()),float(uhel.get())]))
        mechanismus.Zajeb(nový_rám)
        obnova_seznamu()
        okno.destroy()
    def PosuvnáRám():
        nový_rám = CD.RámPosuv(Jméno.get(),np.array([float(x.get()),float(y.get()),float(uhel.get())]),float(rozmer.get()))
        mechanismus.Zajeb(nový_rám)
        obnova_seznamu()
        okno.destroy()

    Frame1 = ctk.CTkFrame(master = okno)
    Frame2 = ctk.CTkFrame(master = okno)

    okno.grid_rowconfigure(0,weight = 1)
    okno.grid_columnconfigure(0, weight = 1)
    okno.grid_columnconfigure(1, weight = 1)

    Frame1.grid(row = 0, column = 0, sticky = "nsew")
    Frame2.grid(row = 0, column = 1, sticky = "nsew")

    Frame1.grid_columnconfigure(0, weight = 1)
    Frame1.grid_columnconfigure(1, weight = 1)
    Frame1.grid_rowconfigure(0,weight = 1)
    Frame1.grid_rowconfigure(1,weight = 1)
    Frame1.grid_rowconfigure(2,weight = 1)
    Frame1.grid_rowconfigure(3,weight = 1)
    Frame1.grid_rowconfigure(4,weight = 1)

    Frame2.grid_columnconfigure(0,weight = 1)
    Frame2.grid_rowconfigure(0,weight = 1)
    Frame2.grid_rowconfigure(1,weight = 1)
    Frame2.grid_rowconfigure(2,weight = 1)

    ctk.CTkLabel(master = Frame1, text = "Jméno").grid(row = 0, column = 0, sticky = "nsew")
    Jméno = ctk.CTkEntry(master = Frame1, placeholder_text = "Cyril")
    Jméno.grid(row = 0, column = 1, sticky = "nsew")

    ctk.CTkLabel(master = Frame1, text = "Poloha x").grid(row = 1,column = 0, sticky = "nsew")
    x = ctk.CTkEntry(master = Frame1, placeholder_text = 0.0)
    x.grid(row= 1, column = 1, sticky = "nsew")

    
    ctk.CTkLabel(master = Frame1, text = "Poloha y").grid(row = 2,column = 0, sticky = "nsew")
    y = ctk.CTkEntry(master = Frame1, placeholder_text = 0.0)
    y.grid(row= 2, column = 1, sticky = "nsew")

    ctk.CTkLabel(master = Frame1, text = "Úhel").grid(row = 3,column = 0, sticky = "nsew")
    uhel = ctk.CTkEntry(master = Frame1, placeholder_text = 0.0)
    uhel.grid(row= 3, column = 1, sticky = "nsew")

    ctk.CTkLabel(master = Frame1, text = "Rozměr").grid(row = 4,column = 0, sticky = "nsew")
    rozmer = ctk.CTkEntry(master = Frame1, placeholder_text = 0.0)
    rozmer.grid(row= 4, column = 1, sticky = "nsew")

    TlačítkoRotační = ctk.CTkButton(master = Frame2, text = "Rotační", command = RotačníRám)
    TlačítkoRotační.grid(row=0, column = 0, sticky = "nsew")

    TlačítkoPosuvná = ctk.CTkButton(master = Frame2, text = "Posuvná", command = PosuvnáRám)
    TlačítkoPosuvná.grid(row = 1, column = 0, sticky = "snew")

def formular_pozadavku(mechanismus,root,obnova_seznamu):
    
    okno = ctk.CTkToplevel(root)
    okno.title("Nový rám")
    okno.geometry("600x300")
    okno.transient(root)
    okno.grab_set()

    def Relativní():
        fixace = CD.FixaceRel(Jméno.get(), float(Hodnota.get()))
        mechanismus.Fixace(fixace)
        obnova_seznamu()
        okno.destroy()

    def Absolutní():
        fixace = CD.FixaceAbs(Jméno.get(), float(Hodnota.get()), Souřadnice.get())
        mechanismus.Fixace(fixace)
        obnova_seznamu()
        okno.destroy()



    okno.grid_columnconfigure(0, weight = 1)
    okno.grid_columnconfigure(1, weight = 1)
    okno.grid_rowconfigure(0, weight = 1)

    Frame1 = ctk.CTkFrame(master = okno)
    Frame2 = ctk.CTkFrame(master = okno)

    
    Frame1.grid_columnconfigure(0, weight = 1)
    Frame1.grid_columnconfigure(1, weight = 1)
    Frame1.grid_rowconfigure(0,weight = 1)
    Frame1.grid_rowconfigure(1,weight = 1)
    Frame1.grid_rowconfigure(2,weight = 1)

    Frame1.grid(row = 0,column = 0, sticky = "nsew")
    Frame2.grid(row = 0,column = 1, sticky = "nsew")

    Frame2.grid_columnconfigure(0, weight = 1)
    Frame2.grid_rowconfigure(0, weight = 1)
    Frame2.grid_rowconfigure(1, weight = 1)


    ctk.CTkLabel(master = Frame1, text = "Jméno").grid(row = 0, column = 0, sticky = "nsew")
    ctk.CTkLabel(master = Frame1, text = "Hodnota").grid(row = 1, column = 0, sticky = "nsew")
    ctk.CTkLabel(master = Frame1, text = "Souřadnice").grid(row = 2, column = 0, sticky = "nsew")

    Jméno = ctk.CTkEntry(master = Frame1, placeholder_text = "Diogenes")
    Hodnota = ctk.CTkEntry(master = Frame1, placeholder_text = 0.0)
    Souřadnice = ctk.CTkEntry(master = Frame1, placeholder_text = "x, y, nebo fi")

    Jméno.grid(row = 0, column = 1, sticky = "nsew")
    Hodnota.grid(row = 1, column = 1, sticky = "nsew")
    Souřadnice.grid(row = 2, column = 1, sticky = "nsew")

    TlačítkoRelativní = ctk.CTkButton(master = Frame2, text = "Relativní", command = Relativní)
    TlačítkoAbsolutní = ctk.CTkButton(master = Frame2, text = "Absolutní", command = Absolutní)
    TlačítkoRelativní.grid(row = 0, column = 0, sticky = "nsew")
    TlačítkoAbsolutní.grid(row = 1, column = 0, sticky = "nsew")

def formular_smaz(mechanismus, root, obnova_seznamu):
    okno = ctk.CTkToplevel(root)
    okno.title("Nový rám")
    okno.geometry("600x300")
    okno.transient(root)
    okno.grab_set()

    def mazej():
        mechanismus.Zabij(jméno.get())
        obnova_seznamu()
        okno.destroy()



    okno.grid_columnconfigure(0, weight = 1)
    okno.grid_columnconfigure(1, weight = 1)
    okno.grid_rowconfigure(0, weight = 1)

    jméno = ctk.CTkEntry(master = okno, placeholder_text = "Jméno")
    jméno.grid(row = 0, column = 0, sticky = "nsew", padx = 10, pady = 5)

    smajlik = r"¯\_(ツ)_/¯"
    smaž = ctk.CTkButton(master = okno, text = smajlik,fg_color = "red", command = mazej)
    smaž.grid(row = 0, column = 1, sticky = "nsew", padx = 10, pady = 5)



