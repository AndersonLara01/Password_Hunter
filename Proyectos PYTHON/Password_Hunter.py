import tkinter as tk
from tkinter import messagebox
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

        self.rondas = 0

        self.ventana_inicio.mainloop()

    def interfaz_juego(self):
        self.titulo.pack_forget()
        self.frame_menu.pack_forget()
        self.ventana_inicio.title("Juego Cazador de contraseñas")
        self.frame_juego = tk.Frame(self.ventana_inicio, bg="#0199FF")
        self.frame_juego.pack(fill="both", expand=True)

        self.boton_regresar = tk.Button(self.frame_juego, text="←", font=("Times new roman", 20), command=self.volver_inicio, bg="#8A8B83")
        self.boton_regresar.pack(side="bottom", anchor="sw", padx=10, pady=10)

        self.texto = tk.Label(self.frame_juego, text="Longitud de la contraseña", font=("Calisto MT", 15))
        self.texto.place(relx=0.5, rely=0.15, anchor="center")
        self.longitud_contraseña = tk.Entry(self.frame_juego, width=20, font=20, justify="center")
        self.longitud_contraseña.place(relx=0.5, rely=0.2, anchor="center", height=25)

        self.boton_validar = tk.Button(self.frame_juego, text="Aceptar", command=self.iniciar_juego, font=("Arial", 12))
        self.boton_validar.place(relx=0.5, rely=0.26, anchor="center", height=30, width=100)

        self.rondas_jugadas = tk.Label(self.frame_juego, text=f"Rondas: {self.rondas}")
        self.rondas_jugadas.place(relx=0, rely=0, anchor="nw")

    def iniciar_juego(self):
        try:
            self.juego = Juego_cazador(self.longitud_contraseña.get())
        except ValueError as error:
            messagebox.showerror("Longitud no válida", str(error))
        self.rondas += 1

    def volver_inicio(self):
        self.frame_juego.destroy()
        self.titulo.pack(fill="both")
        self.frame_menu.pack(fill="both", expand=True)
        self.ventana_inicio.title("Menú principal")


class Juego_cazador:
    def __init__(self, longitud):
        try:
            self.longitud = int(longitud)
        except ValueError as error:
            raise ValueError("Ingresa una longitud entera.") from error

        if self.longitud < 8:
            raise ValueError("La longitud debe ser almenos de ocho.")

class Contraseñas:
    pass

class Cofre(ABC):
    @abstractmethod
    def tipo(self):
        pass

    @abstractmethod
    def puntos(self):
        pass

    @abstractmethod
    def abrir(self):
        pass

if __name__ == "__main__":
    Inicio()
