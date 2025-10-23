#  Proyecto: Las 8 Reinas  
**Curso: Estructuras de Datos**  
**Programa de Ingeniería de Sistemas**

---

##  Descripción

Este proyecto implementa una solución al problema clásico de las **8 reinas** en un tablero de ajedrez 8×8, utilizando **Programación Orientada a Objetos (POO)** y el patrón de arquitectura **Modelo-Vista-Controlador (MVC)**, tal como se exige en el enunciado del curso.

El usuario ingresa una **posición inicial (fila y columna)** para una reina, y el sistema encuentra y muestra **todas las soluciones válidas** compatibles con esa posición, representando cada solución mediante una **pila manual (LIFO)** y almacenando todas las soluciones en una **cola manual (FIFO)**, ambas implementadas desde cero con nodos enlazados, sin usar funciones nativas de Python como `list.append()` o `list.pop()`.

---

##  Estructura del Proyecto
proyecto_reinas/
│
├── main.py
│
└── src/
    ├── model/
    │   ├── nodo_pila.py
    │   ├── pila.py
    │   ├── nodo_cola.py
    │   ├── cola.py
    │   └── reinas_modelo.py
    │
    ├── view/
    │   └── console_view.py
    │
    └── controller/
        └── reinas_controller.py
        
---

##  Ejecución

1. Clona o descarga el repositorio.
2. Abre una terminal en la carpeta del proyecto.
3. Ejecuta el programa con Python:

```bash
python main.py
