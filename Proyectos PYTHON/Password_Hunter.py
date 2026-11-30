import tkinter as tk
import random 

class Inicio():
    
    def __init__(self):
        self.ventanInicio = tk.Tk()
        self.ventanInicio.state("zoomed")
        self.ventanInicio.title("Menú Principal")

        self.ventanInicio.mainloop()

if __name__ == "__main__":
    Inicio() 
    