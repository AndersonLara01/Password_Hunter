import tkinter as tk
from tkinter import messagebox
import json
import random
import string
from abc import ABC, abstractmethod
from datetime import datetime
from pathlib import Path


class ErrorJuego(Exception):
    """Error base para los problemas de entrada y validación del juego."""


class DatoNoNumericoError(ErrorJuego):
    """La longitud proporcionada no se puede interpretar como un entero."""


class LongitudInvalidaError(ErrorJuego):
    """La longitud está fuera del rango permitido."""


class ContraseñaInvalidaError(ErrorJuego):
    """La contraseña no cumple los requisitos para abrir un cofre."""

class Inicio():
    #Construye la ventana y conecta las acciones del jugador con el juego.
    #También muestra las instrucciones y el historial de puntajes, y guarda una
    #partida cuando el jugador sale después de haber completado alguna ronda.

    COLOR_AZUL = "#3D4AA8"
    COLOR_PANEL = "#4855A8"
    COLOR_NEGRO = "#000000"
    COLOR_VERDE = "#C6FF34"
    COLOR_TEXTO = "#FFFFFF"
    COLOR_HISTORIAL = "#EAF6FF"
    COLOR_TEXTO_OSCURO = "#222222"

    def __init__(self):
        #Crea el menú principal y mantiene abierta la ventana de Tkinter.
        self.ventana_inicio = tk.Tk()
        self.ventana_inicio.geometry("1000x700+260+30")
        self.ventana_inicio.title("Menú Principal")

        self.titulo = tk.Label(self.ventana_inicio, text="PASSWORD HUNTER", font=("Felix titling", 45), bg=self.COLOR_NEGRO, fg=self.COLOR_VERDE, height=2)
        self.titulo.pack(fill="both")

        self.frame_menu = tk.Frame(self.ventana_inicio, bg=self.COLOR_AZUL)
        self.frame_menu.pack(fill="both", expand=True)

        self.boton_iniciar = tk.Button(self.frame_menu, text=("Iniciar Juego"), font=("Felix titling", 20), height=3, bg=self.COLOR_NEGRO, fg=self.COLOR_VERDE, activebackground="#252525", activeforeground=self.COLOR_VERDE, command=self.interfaz_juego)
        self.boton_iniciar.place(relx=0.5, rely=0.5, anchor="center")

        self.boton_instrucciones = tk.Button(self.frame_menu, text="Instrucciones", font=("Lucida bright", 18), height=1, width=15, bg=self.COLOR_NEGRO, fg=self.COLOR_VERDE, activebackground="#252525", activeforeground=self.COLOR_VERDE, command=self.mostrar_instrucciones)
        self.boton_instrucciones.place(relx=1, rely=1, anchor="se")

        self.registro_puntajes = RegistroPuntajes()
        self.boton_puntajes = tk.Button(self.frame_menu, text="Puntajes", font=("Lucida bright", 20), height=1, width=10, bg=self.COLOR_NEGRO, fg=self.COLOR_VERDE, activebackground="#252525", activeforeground=self.COLOR_VERDE, command=self.mostrar_puntajes)
        self.boton_puntajes.place(relx=0, rely=1, anchor="sw")

        self.ventana_inicio.mainloop()

    def mostrar_puntajes(self):
        #Muestra las partidas guardadas o informa si no se pueden leer.
        try:
            puntajes = self.registro_puntajes.obtener_puntajes()
        except (OSError, ValueError) as error:
            messagebox.showerror("No se pudieron cargar los puntajes", str(error))
            return

        if not puntajes:
            messagebox.showinfo("Puntajes", "Todavía no hay partidas guardadas.")
            return

        filas = [
            f"{indice}. {partida['fecha']} | {partida['rondas']} rondas | "
            f"{partida['puntaje']} puntos"
            for indice, partida in enumerate(puntajes, start=1)]
        messagebox.showinfo("Historial de puntajes", "\n".join(filas))

    def mostrar_instrucciones(self):
        #Presenta las reglas básicas y la longitud permitida.
        longitud_maxima = len(set(Contraseña.CARACTERES))
        instrucciones = [
            "1. Clic en iniciar juego",
            f"2. Ingresa una longitud entre 8 y {longitud_maxima}.",
            "3. Clic en generar contraseña",
            "4. Decide si quieres continuar jugando (Sí o No)",
            "5. Visualiza el historial de cada ronda",
            "6. Mira tus puntajes haciendo clic \nen el boton de inicio \"Puntajes\"",
            "7. Disfruta el juego :)"
        ]
        messagebox.showinfo("Instrucciones", "\n".join(instrucciones))

    def interfaz_juego(self):
        #Reemplaza el menú por la pantalla de una nueva partida.
        self.juego = JuegoCazador()
        self.rondas = 0
        self.titulo.pack_forget()
        self.frame_menu.pack_forget()
        self.ventana_inicio.title("Juego Cazador de contraseñas")
        self.frame_juego = tk.Frame(self.ventana_inicio, bg=self.COLOR_AZUL)
        self.frame_juego.pack(fill="both", expand=True)

        self.boton_regresar = tk.Button(self.frame_juego, text="←", font=("Times new roman", 20), command=self.volver_inicio, bg=self.COLOR_NEGRO, fg=self.COLOR_VERDE, activebackground="#252525", activeforeground=self.COLOR_VERDE)
        self.boton_regresar.place(relx=0.02, rely=0.98, anchor="sw")

        self.rondas_jugadas = tk.Label(self.frame_juego, text=f"Ronda: {self.rondas}", font=("Arial", 14, "bold"), bg=self.COLOR_AZUL, fg=self.COLOR_TEXTO)
        self.rondas_jugadas.place(relx=0.04, rely=0.04, anchor="nw")

        self.puntaje = tk.Label(self.frame_juego, text=f"Puntaje: {self.juego.obtener_puntaje()}", font=("Arial", 14, "bold"), bg=self.COLOR_AZUL, fg=self.COLOR_TEXTO)
        self.puntaje.place(relx=0.96, rely=0.04, anchor="ne")

        self.panel_controles = tk.Frame(self.frame_juego, bg=self.COLOR_PANEL)
        self.panel_controles.place(relx=0.04, rely=0.15, relwidth=0.51, relheight=0.74)

        self.texto = tk.Label(self.panel_controles, text="Longitud de la contraseña", font=("Arial", 18, "bold"), bg=self.COLOR_PANEL, fg=self.COLOR_TEXTO)
        self.texto.place(relx=0.5, rely=0.12, anchor="center")

        self.longitud_contraseña = tk.Entry(self.panel_controles, width=20, font=("Arial", 16), justify="center", bg="#FFFFFF", fg=self.COLOR_TEXTO_OSCURO, insertbackground=self.COLOR_TEXTO_OSCURO)
        self.longitud_contraseña.place(relx=0.5, rely=0.25, anchor="center", height=36)

        self.boton_validar = tk.Button(self.panel_controles, text="Generar contraseña", command=self.iniciar_juego, font=("Arial", 12, "bold"), bg=self.COLOR_NEGRO, fg=self.COLOR_VERDE, activebackground="#252525", activeforeground=self.COLOR_VERDE)
        self.boton_validar.place(relx=0.5, rely=0.39, anchor="center", height=38, width=190)

        tk.Label(self.panel_controles, text="↓ Contraseña generada ↓", font=("Arial", 15, "bold"), bg=self.COLOR_PANEL, fg=self.COLOR_TEXTO).place(relx=0.5, rely=0.55, anchor="center")

        self.contraseña_generada = tk.Entry(self.panel_controles, width=40, font=("Arial", 14), justify="center", state="readonly", readonlybackground=self.COLOR_HISTORIAL, fg=self.COLOR_TEXTO_OSCURO)
        self.contraseña_generada.place(relx=0.5, rely=0.66, anchor="center", height=38)

        self.panel_historial = tk.LabelFrame(self.frame_juego, text="Historial de cofres", font=("Arial", 14, "bold"), bg=self.COLOR_HISTORIAL, fg=self.COLOR_TEXTO_OSCURO, padx=10, pady=10)
        self.panel_historial.place(relx=0.59, rely=0.15, relwidth=0.37, relheight=0.74)

        scrollbar_historial = tk.Scrollbar(self.panel_historial)
        scrollbar_historial.pack(side="right", fill="y")
        self.historial = tk.Listbox(self.panel_historial, font=("Consolas", 11), yscrollcommand=scrollbar_historial.set, activestyle="none", bg=self.COLOR_HISTORIAL, fg=self.COLOR_TEXTO_OSCURO, selectbackground=self.COLOR_AZUL, selectforeground=self.COLOR_TEXTO)
        self.historial.pack(side="left", fill="both", expand=True)
        scrollbar_historial.configure(command=self.historial.yview)

    def iniciar_juego(self):
        #Genera una contraseña, sortea el cofre y procesa errores de entrada.
        #Una entrada no numérica o fuera del rango se convierte en una ronda
        #maldita, como indica la regla del juego.

        try:
            self.juego.generar_contraseña(self.longitud_contraseña.get())

            self.contraseña_generada.configure(state="normal")
            self.contraseña_generada.delete(0, tk.END)
            self.contraseña_generada.insert(0, self.juego.contraseña)
            self.contraseña_generada.configure(state="readonly")

            cofre = Cofre.seleccionar(self.juego.longitud, self.juego.contraseña)
        except (DatoNoNumericoError, LongitudInvalidaError) as error:
            # Una entrada incorrecta también cuenta como error y activa el cofre maldito.
            self.contraseña_generada.configure(state="normal")
            self.contraseña_generada.delete(0, tk.END)
            self.contraseña_generada.configure(state="readonly")
            self.mostrar_cofre(Cofre_Maldito(), "", f"Entrada no válida: {error}")
            return
        except ContraseñaInvalidaError as error:
            self.mostrar_cofre(Cofre_Maldito(), self.juego.contraseña, f"Contraseña inválida: {error}")
            return

        self.mostrar_cofre(cofre, self.juego.contraseña)

    def mostrar_cofre(self, cofre, contraseña, mensaje_adicional=""):
        #Aplica el resultado de la ronda, actualiza la pantalla y consulta si continúa.
        puntos = cofre.abrir(contraseña)
        self.juego.sumar_puntos(puntos)

        self.rondas += 1
        self.rondas_jugadas.configure(text=f"Ronda: {self.rondas}")
        self.puntaje.configure(text=f"Puntaje: {self.juego.obtener_puntaje()}")
        self.historial.insert(tk.END,
            f"Ronda {self.rondas} | {cofre.tipo()} | {puntos:+} pts | "
            f"Total: {self.juego.obtener_puntaje()}")
        self.historial.see(tk.END)

        mensaje = f"{cofre.ultimo_resultado}\n\n"
        if mensaje_adicional:
            mensaje = f"{mensaje_adicional}\n\n{mensaje}"
        mensaje += (f"Puntaje actual: {self.juego.obtener_puntaje()}\n"
            "¿Quieres continuar jugando?")

        continuar = messagebox.askyesno("Cofre obtenido", mensaje)
        if not continuar:
            self.volver_inicio()

    def volver_inicio(self):
        #Guarda la partida si corresponde y vuelve a mostrar el menú.
        # Solo se registra una partida cuando el jugador ya completó alguna ronda.
        if hasattr(self, "juego") and self.rondas > 0:
            try:
                self.registro_puntajes.guardar(self.juego.obtener_puntaje(), self.rondas)
            except (OSError, ValueError) as error:
                messagebox.showerror("No se pudo guardar el puntaje", str(error))
                return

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


class RegistroPuntajes:
    #Guarda y consulta el historial de partidas en un archivo JSON.

    def __init__(self, archivo=None):
        #Prepara la ruta del archivo de puntajes.
        self.archivo = (
            Path(archivo)
            if archivo is not None
            else Path(__file__).with_name("puntajes.json"))

    def obtener_puntajes(self):
        #Devuelve las partidas ordenadas de mayor a menor puntaje.
        #Si el archivo aún no existe, devuelve una lista vacía. Si su contenido
        #no es JSON válido o no tiene la estructura esperada, lanza ValueError.
        
        if not self.archivo.exists():
            return []

        try:
            with self.archivo.open("r", encoding="utf-8") as archivo:
                puntajes = json.load(archivo)
        except json.JSONDecodeError as error:
            raise ValueError(
                f"El archivo {self.archivo.name} contiene datos inválidos.") from error

        if not isinstance(puntajes, list) or any(
            not isinstance(partida, dict)
            or not isinstance(partida.get("puntaje"), int)
            or not isinstance(partida.get("rondas"), int)
            or not isinstance(partida.get("fecha"), str)
            for partida in puntajes):
            raise ValueError(
                f"El archivo {self.archivo.name} no tiene un formato de puntajes válido.")

        return sorted(puntajes, key=lambda partida: (partida["puntaje"], partida["fecha"]), reverse=True)

    def guardar(self, puntaje, rondas):
        #Añade una partida con la fecha actual y guarda el historial.
        puntajes = self.obtener_puntajes()
        puntajes.append(
            {
                "puntaje": puntaje,
                "rondas": rondas,
                "fecha": datetime.now().strftime("%Y-%m-%d %H:%M"),
            })

        with self.archivo.open("w", encoding="utf-8") as archivo:
            json.dump(puntajes, archivo, ensure_ascii=False, indent=2)


class JuegoCazador:
    #Mantiene el estado de una partida: contraseña, longitud y puntaje.

    def __init__(self, longitud=None):
        #Inicia el puntaje en cero y genera contraseña si recibe longitud.
        self.puntaje = 0
        self.longitud = None
        self.contraseña = None
        if longitud is not None:
            self.generar_contraseña(longitud)

    def generar_contraseña(self, longitud):
        #Convierte y valida la longitud antes de crear una contraseña.

        try:
            # Acepta texto de la interfaz o un entero al crear el juego desde código.
            if isinstance(longitud, bool):
                raise ValueError
            valor = longitud.strip() if isinstance(longitud, str) else longitud
            nueva_longitud = int(valor)
            if not isinstance(valor, (int, str)):
                raise ValueError
        except (TypeError, ValueError) as error:
            raise DatoNoNumericoError(
                "Ingresa la longitud usando un número entero.") from error

        # No es posible pedir más caracteres que los disponibles.
        longitud_maxima = len(set(Contraseña.CARACTERES))
        if not 8 <= nueva_longitud <= longitud_maxima:
            raise LongitudInvalidaError(
                f"La longitud debe estar entre 8 y {longitud_maxima} caracteres.")

        generador = Contraseña()
        nueva_contraseña = generador.generar(nueva_longitud)
        self.longitud = nueva_longitud
        self.contraseña = nueva_contraseña

    def sumar_puntos(self, puntos):
        self.puntaje += puntos

    def obtener_puntaje(self):
        return self.puntaje


class Contraseña:
    #Genera contraseñas aleatorias y comprueba todos sus requisitos.

    MAYUSCULAS = string.ascii_uppercase
    MINUSCULAS = string.ascii_lowercase
    NUMEROS = string.digits
    ESPECIALES = "¿¡?=)(/¨*+-%&$!.#"
    # Este conjunto es la fuente única para completar la contraseña sin repetir.
    CARACTERES = MAYUSCULAS + MINUSCULAS + NUMEROS + ESPECIALES

    def __init__(self):
        #Crea un generador aleatorio para escoger caracteres.
        self.generador = random.SystemRandom()

    def generar(self, longitud):
        #Genera una contraseña única de la longitud indicada.

        longitud_maxima = len(set(self.CARACTERES))
        if not 8 <= longitud <= longitud_maxima:
            raise LongitudInvalidaError(
                f"La longitud debe estar entre 8 y {longitud_maxima} caracteres.")

        # Se elige un carácter de cada categoría obligatoria antes de completar.
        contraseña = [
            self.generador.choice(self.MAYUSCULAS),
            self.generador.choice(self.MINUSCULAS),
            self.generador.choice(self.NUMEROS),
            self.generador.choice(self.ESPECIALES),]

        # La selección sin reemplazo evita repeticiones; luego se mezcla el orden.
        disponibles = list(set(self.CARACTERES) - set(contraseña))
        while len(contraseña) < longitud:
            caracter = self.generador.choice(disponibles)
            contraseña.append(caracter)
            disponibles.remove(caracter)

        self.generador.shuffle(contraseña)
        resultado = "".join(contraseña)

        if not self.validar(resultado):
            raise ContraseñaInvalidaError(
                "No fue posible generar una contraseña válida.")

        return resultado

    def validar(self, contraseña):
        if not isinstance(contraseña, str):
            return False
        # Comprueba longitud, unicidad y la presencia de cada categoría obligatoria.
        return (
            len(contraseña) >= 8
            and len(set(contraseña)) == len(contraseña)
            and any(caracter in self.MAYUSCULAS for caracter in contraseña)
            and any(caracter in self.MINUSCULAS for caracter in contraseña)
            and any(caracter in self.NUMEROS for caracter in contraseña)
            and any(caracter in self.ESPECIALES for caracter in contraseña))

    def validar_o_lanzar(self, contraseña):
        if not self.validar(contraseña):
            raise ContraseñaInvalidaError(
                "La contraseña no cumple todos los requisitos.")


class Cofre(ABC):
    #Interfaz común para los cofres y selector ponderado de recompensas.

    def __init__(self, nombre):
        self.nombre = nombre
        self.ultimo_resultado = ""
        self.generador = random.SystemRandom()

    @classmethod
    def seleccionar(cls, longitud, contraseña):
        #Sortea un cofre común, raro o legendario según la longitud.
        #La contraseña debe ser válida para participar. Una mayor longitud
        #aumenta las probabilidades de cofres raros y legendarios.
        # Una contraseña inválida no participa en el sorteo: debe recibir el cofre maldito.
        
        Contraseña().validar_o_lanzar(contraseña)

        cofres = (
            Cofre_Comun(),
            Cofre_Raro(),
            Cofre_Legendario())
        return random.SystemRandom().choices(cofres, weights=[cofre.probabilidad(longitud) for cofre in cofres], k=1,)[0]

    def caracteres_extra(self, longitud):
        # Limita a 25 los caracteres que influyen en las probabilidades 
        # de cofres raros y legendarios.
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
    #Cofre de mayor probabilidad y recompensa de 10 puntos.

    def __init__(self):
        super().__init__("Común")

    def tipo(self):
        return self.nombre

    def probabilidad(self, longitud):
        return 0.60 - self.caracteres_extra(longitud) * 0.01

    def puntos(self):
        return 10

    def abrir(self, contraseña):
        if not Contraseña().validar(contraseña):
            self.ultimo_resultado = "Contraseña inválida"
            return 0

        self.ultimo_resultado = "Cofre común +10 puntos"
        return self.puntos()

class Cofre_Raro(Cofre):
    #Cofre de probabilidad intermedia que recompensa 25 puntos.

    def __init__(self):
        super().__init__("Raro")

    def tipo(self):
        return self.nombre

    def probabilidad(self, longitud):
        return 0.25 + self.caracteres_extra(longitud) * 0.01

    def puntos(self):
        return 25

    def abrir(self, contraseña):
        if not Contraseña().validar(contraseña):
            self.ultimo_resultado = "Contraseña inválida"
            return 0

        self.ultimo_resultado = "Cofre raro +25 puntos"
        return self.puntos()

class Cofre_Legendario(Cofre):
    #Cofre de menor probabilidad inicial que recompensa 50 puntos.

    def __init__(self):
        super().__init__("Legendario")

    def tipo(self):
        return self.nombre

    def probabilidad(self, longitud):
        return 0.15 + self.caracteres_extra(longitud) * 0.01

    def puntos(self):
        return 50

    def abrir(self, contraseña):
        if not Contraseña().validar(contraseña):
            self.ultimo_resultado = "Contraseña inválida"
            return 0

        self.ultimo_resultado = "Cofre legendario +50 puntos"
        return self.puntos()

class Cofre_Maldito(Cofre):
    #Cofre de penalización usado cuando la contraseña 
    # no es válida o el usuario se equivoca.

    def __init__(self):
        super().__init__("Maldito")

    def tipo(self):
        return self.nombre

    def probabilidad(self, longitud):
        return 0

    def puntos(self):
        return -20 

    def abrir(self, contraseña):
        if Contraseña().validar(contraseña):
            self.ultimo_resultado = "La contraseña es válida; no se aplica el cofre maldito."
            return 0

        # El castigo se aplica tanto a una contraseña inválida como a una entrada errónea.
        self.ultimo_resultado = "Cofre maldito -20 puntos"
        return self.puntos()


if __name__ == "__main__":
    Inicio()
