import tkinter as tk
import random 
from abc import ABC, abstractmethod

class Inicio():
    
    def __init__(self):
        self.ventana_inicio = tk.Tk()
        self.ventana_inicio.geometry("1000x700+260+30")
        self.ventana_inicio.title("Menú Principal")

        self.titulo = tk.Label(self.ventana_inicio, text="PASSWORD HUNTER", font=("Felix titling", 45), bg="#B3245B", height=2)
        self.titulo.pack(fill="both")

        self.frame_menu = tk.Frame(self.ventana_inicio, bg="#1EB6D4")
        self.frame_menu.pack(fill="both", expand=True)

        self.boton_iniciar = tk.Button(self.frame_menu, text=("Iniciar Juego"), font=("Felix titling", 20), height=3, command=self.interfaz_juego)
        self.boton_iniciar.place(relx=0.5, rely=0.5, anchor="center")

        self.boton_instrucciones = tk.Button(self.frame_menu, text="Instrucciones", font=("Felix titling", 10), height=2, width=15)
        self.boton_instrucciones.place(relx=1, rely=1, anchor="se")

        self.boton_puntajes = tk.Button(self.frame_menu, text="Puntajes", font=("Felix titling", 10), height=2, width=15)
        self.boton_puntajes.place(relx=0, rely=1, anchor="sw")

        self.ventana_inicio.mainloop()

    def interfaz_juego(self):
        self.titulo.pack_forget()
        self.frame_menu.pack_forget()
        self.ventana_inicio.title("Juego Cazador de contraseñas")
        self.frame_juego = tk.Frame(self.ventana_inicio, bg="#0199FF")
        self.frame_juego.pack(fill="both", expand=True)

        self.boton_regresar = tk.Button(self.frame_juego, text="←", font=("Times new roman", 20), command=self.volver_inicio, bg="#5D5E58")
        self.boton_regresar.pack(side="top", anchor="se", padx=10, pady=10)

    def volver_inicio(self):
        self.frame_juego.destroy()
        self.titulo.pack(fill="both")
        self.frame_menu.pack(fill="both", expand=True)
        self.ventana_inicio.title("Menú principal")

class Juego_cazador:
    pass

class Contraseñas:
    pass

class Cofre(ABC):
    @abstractmethod
    def tipo():
        pass

    @abstractmethod
    def puntos(self):
        pass

    @abstractmethod
    def abrir():
        pass

if __name__ == "__main__":
    Inicio()
    