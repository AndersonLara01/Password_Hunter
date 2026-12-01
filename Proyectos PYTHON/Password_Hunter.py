import tkinter as tk
from tkinter import messagebox
import random
import string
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

        self.puntaje = tk.Label(self.frame_juego, text="Puntaje: 0", font=("Arial", 12))
        self.puntaje.place(relx=1, rely=0, anchor="ne")

        self.contraseña_generada = tk.Entry(
            self.frame_juego,
            width=40,
            font=("Arial", 14),
            justify="center",
            state="readonly",
        )
        self.contraseña_generada.place(
            relx=0.5,
            rely=0.32,
            anchor="center",
            height=35,
        )

    def iniciar_juego(self):
        try:
            if hasattr(self, "juego"):
                self.juego.generar_contraseña(self.longitud_contraseña.get())
            else:
                self.juego = Juego_cazador(self.longitud_contraseña.get())

            self.contraseña_generada.configure(state="normal")
            self.contraseña_generada.delete(0, tk.END)
            self.contraseña_generada.insert(0, self.juego.contraseña)
            self.contraseña_generada.configure(state="readonly")

            cofre = Cofre.seleccionar(
                self.juego.longitud,
                self.juego.contraseña,
            )
            puntos = cofre.abrir(self.juego.contraseña)
            self.juego.sumar_puntos(puntos)

            self.rondas += 1
            self.rondas_jugadas.configure(text=f"Rondas: {self.rondas}")
            self.puntaje.configure(text=f"Puntaje: {self.juego.obtener_puntaje()}")

            continuar = messagebox.askyesno(
                "Cofre obtenido",
                f"{cofre.ultimo_resultado}\n\n"
                f"Puntaje actual: {self.juego.obtener_puntaje()}\n"
                "¿Quieres continuar jugando?",
            )
            if not continuar:
                self.volver_inicio()
        except ValueError as error:
            messagebox.showerror("Longitud no válida", str(error))

    def volver_inicio(self):
        if hasattr(self, "frame_juego") and self.frame_juego.winfo_exists():
            self.frame_juego.destroy()
        if hasattr(self, "contraseña_generada"):
            delattr(self, "contraseña_generada")
        if hasattr(self, "juego"):
            delattr(self, "juego")
        self.rondas = 0
        self.titulo.pack(fill="both")
        self.frame_menu.pack(fill="both", expand=True)
        self.ventana_inicio.title("Menú principal")


class Juego_cazador:
    def __init__(self, longitud):
        self.puntaje = 0
        self.generar_contraseña(longitud)

    def generar_contraseña(self, longitud):
        try:
            nueva_longitud = int(longitud)
        except ValueError as error:
            raise ValueError("Ingresa una longitud entera.") from error

        if nueva_longitud < 8:
            raise ValueError("La longitud debe ser al menos de ocho caracteres")

        generador = Contraseñas()
        nueva_contraseña = generador.generar(nueva_longitud)
        self.longitud = nueva_longitud
        self.contraseña = nueva_contraseña

    def sumar_puntos(self, puntos):
        self.puntaje += puntos

    def obtener_puntaje(self):
        return self.puntaje

class Contraseñas:
    MAYUSCULAS = string.ascii_uppercase
    MINUSCULAS = string.ascii_lowercase
    NUMEROS = string.digits
    ESPECIALES = "¿¡?=)(/¨*+-%&$#!"
    CARACTERES = MAYUSCULAS + MINUSCULAS + NUMEROS + ESPECIALES

    def __init__(self):
        self.generador = random.SystemRandom()

    def generar(self, longitud):
        if longitud < 8:
            raise ValueError("La longitud debe ser al menos de ocho caracteres.")
        if longitud > len(set(self.CARACTERES)):
            raise ValueError(
                f"La longitud no puede ser mayor que {len(set(self.CARACTERES))} "
                "porque no puede haber caracteres repetidos.")

        contraseña = [
            self.generador.choice(self.MAYUSCULAS),
            self.generador.choice(self.MINUSCULAS),
            self.generador.choice(self.NUMEROS),
            self.generador.choice(self.ESPECIALES),]

        disponibles = list(set(self.CARACTERES) - set(contraseña))
        while len(contraseña) < longitud:
            caracter = self.generador.choice(disponibles)
            contraseña.append(caracter)
            disponibles.remove(caracter)

        self.generador.shuffle(contraseña)
        resultado = "".join(contraseña)

        if not self.validar(resultado):
            raise RuntimeError("No fue posible generar una contraseña válida.")

        return resultado

    def validar(self, contraseña):
        return (
            len(contraseña) >= 8
            and len(set(contraseña)) == len(contraseña)
            and any(caracter in self.MAYUSCULAS for caracter in contraseña)
            and any(caracter in self.MINUSCULAS for caracter in contraseña)
            and any(caracter in self.NUMEROS for caracter in contraseña)
            and any(caracter in self.ESPECIALES for caracter in contraseña)
        )

class Cofre(ABC):
    def __init__(self, nombre):
        self.nombre = nombre
        self.ultimo_resultado = ""
        self.generador = random.SystemRandom()

    @classmethod
    def seleccionar(cls, longitud, contraseña):
        if not Contraseñas().validar(contraseña):
            return Cofre_Maldito()

        cofres = (
            Cofre_Comun(),
            Cofre_Raro(),
            Cofre_Legendario(),
        )
        return random.SystemRandom().choices(
            cofres,
            weights=[cofre.probabilidad(longitud) for cofre in cofres],
            k=1,)[0]

    def caracteres_extra(self, longitud):
        return min(max(longitud - 8, 0), 25)

    @abstractmethod
    def tipo(self):
        pass

    @abstractmethod
    def probabilidad(self, longitud):
        pass

    @abstractmethod
    def puntos(self):
        pass

    @abstractmethod
    def abrir(self, contraseña):
        pass

class Cofre_Comun(Cofre):
    def __init__(self):
        super().__init__("Común")

    def tipo(self):
        return self.nombre

    def probabilidad(self, longitud):
        return 0.60 - self.caracteres_extra(longitud) * 0.01

    def puntos(self):
        return 10

    def abrir(self, contraseña):
        if not Contraseñas().validar(contraseña):
            self.ultimo_resultado = "Contraseña inválida"
            return 0

        self.ultimo_resultado = "Cofre común +10 puntos"
        return self.puntos()

class Cofre_Raro(Cofre):
    def __init__(self):
        super().__init__("Raro")

    def tipo(self):
        return self.nombre

    def probabilidad(self, longitud):
        return 0.25

    def puntos(self):
        return 25

    def abrir(self, contraseña):
        if not Contraseñas().validar(contraseña):
            self.ultimo_resultado = "Contraseña inválida"
            return 0

        self.ultimo_resultado = "Cofre raro +25 puntos"
        return self.puntos()

class Cofre_Legendario(Cofre):
    def __init__(self):
        super().__init__("Legendario")

    def tipo(self):
        return self.nombre

    def probabilidad(self, longitud):
        return 0.15 + self.caracteres_extra(longitud) * 0.01

    def puntos(self):
        return 50

    def abrir(self, contraseña):
        if not Contraseñas().validar(contraseña):
            self.ultimo_resultado = "Contraseña inválida"
            return 0

        self.ultimo_resultado = "Cofre legendario +50 puntos"
        return self.puntos()

class Cofre_Maldito(Cofre):
    def __init__(self):
        super().__init__("Maldito")

    def tipo(self):
        return self.nombre

    def probabilidad(self, longitud):
        return 0

    def puntos(self):
        return -20 

    def abrir(self, contraseña):
        if Contraseñas().validar(contraseña):
            self.ultimo_resultado = "La contraseña es válida; no se aplica el cofre maldito."
            return 0

        self.ultimo_resultado = "Cofre maldito -20 puntos"
        return self.puntos()


if __name__ == "__main__":
    Inicio()
