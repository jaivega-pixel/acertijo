# 🟡 Juego de "Objetivo y Trampas" con Tkinter y Hilos (Python)

Este es un proyecto sencillo pero muy útil para entender **interfaces gráficas (Tkinter)** y **programación con hilos (threading)** en Python.  
El objetivo del juego es tocar el botón amarillo (“OBJETIVO”) **5 veces**, evitando por completo los botones rojos (“TRAMPA”).

Cada vez que tocas el botón objetivo:
- Aparecen **5 trampas nuevas**
- Todo se mueve cada vez más rápido
- Si por error haces clic en una trampa → pierdes

El movimiento de los botones se logra mediante un **hilo secundario**, mientras que toda la lógica gráfica se maneja desde el **hilo principal de Tkinter**, respetando las reglas de seguridad de la librería.

---

## 🎮 ¿Cómo se juega?

1. Aparece un botón amarillo que se mueve y rebota por la pantalla.
2. Debes hacer clic sobre él **5 veces**.
3. Cada clic crea **5 trampas rojas** que también se mueven.
4. Si tocas una trampa → **pierdes automáticamente**.
5. Si logras los 5 clics al objetivo → **ganas**.

---

## 🧠 ¿Qué conceptos prácticos aprendes con este proyecto?

### ✔ Uso básico de Tkinter:
- Ventanas
- Frames
- Botones
- Gestión de posiciones con `.place()`
- Manejo del ciclo de eventos con `.after()`

### ✔ Hilos en Python (`threading.Thread`)
- Cómo crear un hilo personalizado
- Cómo sincronizarlo con el hilo principal
- Cómo detener un hilo de forma segura

### ✔ Animación sencilla sin librerías externas
- Movimiento por coordenadas
- Rebotes en los bordes
- Velocidades aleatorias

### ✔ Buenas prácticas
- Nunca modificar la interfaz gráfica desde un hilo secundario
- Comunicación simple mediante banderas (`tick`)
- Limpieza de recursos al cerrar la app

---

## 🧵 ¿Cómo funciona el hilo?

Tkinter no permite modificar widgets desde hilos externos.  
Por eso este proyecto usa un patrón muy seguro:

1. **Hilo secundario** → marca un “tick” cada cierto tiempo (`juego.tick = True`)
2. **Hilo principal (Tkinter)** → revisa la variable `tick` y si está activa:
   - mueve los botones
   - actualiza posiciones
   - controla rebotes

Esto permite animación fluida sin bloquear la interfaz.

---

## 🚀 ¿Cómo ejecutar el proyecto?

1. Asegúrate de tener Python 3 instalado.
2. Descarga o clona este repositorio.
3. Corre el archivo principal:

```bash
python main.py
