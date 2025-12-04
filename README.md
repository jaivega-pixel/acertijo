# Juego de "Objetivo y Trampas" con Tkinter y Hilos (Python)

Este proyecto muestra de manera sencilla cómo integrar interfaces gráficas con Tkinter y programación con hilos (threading) en Python.  
El objetivo del juego es tocar el botón amarillo (“OBJETIVO”) cinco veces, evitando hacer clic en cualquiera de los botones rojos (“TRAMPA”).

Cada vez que tocas el botón objetivo:
- Se crean cinco trampas nuevas.
- Todos los botones continúan moviéndose y rebotando en los bordes.
- Si haces clic en una trampa, pierdes de inmediato.
- Si logras hacer cinco clics al objetivo, ganas.

El movimiento continuo se logra gracias a un hilo secundario que genera señales de actualización, mientras el hilo principal (el de Tkinter) se encarga de mover los botones en pantalla.

---

## Cómo se juega

1. Aparece un botón amarillo que se mueve dentro del área.
2. Debes hacer clic sobre él cinco veces.
3. Cada clic correcto añade cinco trampas rojas en movimiento.
4. Si tocas una trampa, pierdes.
5. Si completas los cinco clics al objetivo, ganas el juego.

---

## Conceptos que se aprenden con este proyecto

### Uso básico de Tkinter
- Creación de ventanas
- Uso de frames
- Botones
- Posicionamiento con `.place()`
- Manejo del ciclo de eventos con `.after()`

### Programación con hilos en Python
- Crear un hilo personalizado usando `threading.Thread`
- Sincronización segura entre hilos
- Detención ordenada de un hilo

### Animación básica sin librerías externas
- Movimiento por coordenadas
- Rebotes
- Velocidades y posiciones aleatorias

### Buenas prácticas
- No modificar la interfaz gráfica desde hilos secundarios
- Comunicación mediante una bandera compartida (`tick`)
- Limpieza de recursos al cerrar la aplicación

---

## Cómo funciona el hilo

Tkinter no permite modificar widgets desde hilos externos.  
Por esa razón, este proyecto usa un patrón seguro:

1. El hilo secundario activa una bandera (`juego.tick = True`) cada cierto tiempo.
2. El hilo principal de Tkinter revisa esa bandera.
3. Si está activa, el hilo principal mueve todos los botones y actualiza la animación.

De esta forma, la interfaz nunca se bloquea y la animación fluye correctamente.

---

## Cómo ejecutar el proyecto

1. Tener instalado Python 3.
2. Descargar o clonar el repositorio.
3. Ejecutar el archivo:

```bash
python main.py
