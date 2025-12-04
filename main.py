import tkinter as tk
from tkinter import messagebox
import threading
import time
import random

'''
import tkinter as tk
Se importa la librería que permite crear la ventana y los botones del juego. Se usa el alias "tk" para escribir tk.Tk(), tk.Button(), tk.Frame(), etc.

from tkinter import messagebox
Se importa el módulo que muestra ventanas emergentes como "Ganaste" o "Perdiste".

import threading
Se importa la librería que permite crear y manejar hilos. Se usa para el hilo que genera los ticks de movimiento del juego.

import time
Se importa para poder pausar el hilo usando time.sleep(), controlando la velocidad del juego.

import random
Se importa para generar posiciones y velocidades aleatorias para los botones, haciendo que se muevan de forma diferente cada vez.
'''

# ----------------- HILO QUE GENERA TICKS ----------------- #

class HiloMovimiento(threading.Thread):
    """
    Hilo muy simple:
    - Cada cierto tiempo pone self.tick = True
    - El hilo principal (Tkinter) lee esa variable y mueve botones
    """
    def __init__(self, juego, intervalo=0.02):
        super().__init__(daemon=True)
        self.juego = juego
        self.intervalo = intervalo
        self._detener = False

    def run(self):
        while not self._detener:
            time.sleep(self.intervalo)
            # Marcar que hay un tick listo
            self.juego.tick = True

    def detener(self):
        self._detener = True


# ----------------- BOTÓN QUE SE MUEVE ----------------- #

class BotonMovil:
    def __init__(self, juego, area, es_objetivo=False, velocidad=3):
        self.juego = juego
        self.area = area
        self.es_objetivo = es_objetivo
        self.velocidad = velocidad

        if es_objetivo:
            self.texto = "OBJETIVO"
            self.color_fondo = "yellow"
            self.ancho = 90
            self.alto = 40
        else:
            self.texto = "TRAMPA"
            self.color_fondo = "salmon"
            self.ancho = 70
            self.alto = 40

        self.boton = tk.Button(
            self.area,
            text=self.texto,
            bg=self.color_fondo,
            command=self.al_hacer_click
        )

        self.ancho_area = int(area["width"])
        self.alto_area = int(area["height"])

        x = random.randint(0, self.ancho_area - self.ancho)
        y = random.randint(0, self.alto_area - self.alto)

        self.boton.place(x=x, y=y, width=self.ancho, height=self.alto)

        self.vx = random.randint(-self.velocidad, self.velocidad)
        self.vy = random.randint(-self.velocidad, self.velocidad)

        if self.vx == 0 and self.vy == 0:
            self.vx = self.velocidad

    def mover(self):
        x = self.boton.winfo_x()
        y = self.boton.winfo_y()

        w = self.boton.winfo_width() or self.ancho
        h = self.boton.winfo_height() or self.alto

        nx = x + self.vx
        ny = y + self.vy

        # Rebote horizontal
        if nx <= 0 or nx + w >= self.ancho_area:
            self.vx = -self.vx
            nx = max(0, min(self.ancho_area - w, nx))

        # Rebote vertical
        if ny <= 0 or ny + h >= self.alto_area:
            self.vy = -self.vy
            ny = max(0, min(self.alto_area - h, ny))

        self.boton.place(x=nx, y=ny)

    def al_hacer_click(self):
        if self.es_objetivo:
            self.juego.objetivo_click()
        else:
            self.juego.trampa_click()

    def destruir(self):
        self.boton.destroy()


# ----------------- JUEGO ----------------- #

class Juego(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Juego con hilos sin colas")
        self.resizable(False, False)

        self.tick = False  # variable compartida entre hilo y GUI
        self.ejecutando = True
        self.clics = 0

        self.area = tk.Frame(self, width=600, height=400, bg="lightgray")
        self.area.pack(padx=10, pady=10)
        self.area.pack_propagate(False)

        self.objetivo = BotonMovil(self, self.area, es_objetivo=True, velocidad=6)
        self.trampas = []

        # Iniciar hilo
        self.hilo = HiloMovimiento(self)
        self.hilo.start()

        # Loop de Tkinter que revisa si hay ticks
        self.revisar_ticks()

        self.protocol("WM_DELETE_WINDOW", self.cerrar)

    def revisar_ticks(self):
        if self.tick and self.ejecutando:
            self.tick = False

            # mover botones
            self.objetivo.mover()
            for t in self.trampas:
                t.mover()

        # revisar otra vez en 10 ms
        self.after(10, self.revisar_ticks)

    def objetivo_click(self):
        if not self.ejecutando:
            return

        self.clics += 1
        self.crear_trampas(5)

        if self.clics >= 5:
            self.ganar()

    def crear_trampas(self, n):
        for _ in range(n):
            t = BotonMovil(self, self.area, es_objetivo=False, velocidad=4)
            self.trampas.append(t)

    def trampa_click(self):
        if self.ejecutando:
            self.perder("Tocaste una trampa.")

    def ganar(self):
        self.ejecutando = False
        messagebox.showinfo("Ganaste", "Felicitaciones, tocaste el objetivo 5 veces.")
        self.cerrar()

    def perder(self, msg):
        self.ejecutando = False
        messagebox.showinfo("Perdiste", msg)
        self.cerrar()

    def cerrar(self):
        self.ejecutando = False
        self.hilo.detener()
        self.objetivo.destruir()
        for t in self.trampas:
            t.destruir()
        self.destroy()


if __name__ == "__main__":
    juego = Juego()
    juego.mainloop()
