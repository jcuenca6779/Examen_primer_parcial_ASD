# Análisis de Rendimiento: Procesos vs. Hilos

En este experimento, se ejecutaron 20 tareas con dificultad variable (simulada con `time.sleep()`).

## Resultados Obtenidos
"Ejecutando con Hilos
Iniciando tarea 0 (dificultad: 2)
Iniciando tarea 1 (dificultad: 5)
Iniciando tarea 2 (dificultad: 4)
Iniciando tarea 3 (dificultad: 4)
Iniciando tarea 4 (dificultad: 3)
Iniciando tarea 5 (dificultad: 2)
Iniciando tarea 6 (dificultad: 2)
Iniciando tarea 7 (dificultad: 2)
Iniciando tarea 8 (dificultad: 4)
Iniciando tarea 9 (dificultad: 3)
Iniciando tarea 10 (dificultad: 2)
Iniciando tarea 11 (dificultad: 2)
Iniciando tarea 12 (dificultad: 3)
Iniciando tarea 13 (dificultad: 5)
Iniciando tarea 14 (dificultad: 1)
Iniciando tarea 15 (dificultad: 5)
Iniciando tarea 16 (dificultad: 1)
Iniciando tarea 17 (dificultad: 1)
Iniciando tarea 18 (dificultad: 2)
Iniciando tarea 19 (dificultad: 3)
Tarea 14 completada.
Tarea 16 completada.
Tarea 17 completada.
Tarea 0 completada.
Tarea 5 completada.
Tarea 6 completada.
Tarea 7 completada.
Tarea 11 completada.
Tarea 10 completada.
Tarea 18 completada.
Tarea 4 completada.
Tarea 9 completada.
Tarea 12 completada.
Tarea 19 completada.
Tarea 3 completada.
Tarea 2 completada.
Tarea 8 completada.
Tarea 1 completada.
Tarea 13 completada.
Tarea 15 completada.

Tiempo total: 0.5056 segundos
Tareas completadas: 20

Ejecutando con Procesos
Iniciando tarea 0 (dificultad: 2)
Iniciando tarea 2 (dificultad: 4)
Iniciando tarea 1 (dificultad: 5)
Iniciando tarea 4 (dificultad: 3)
Iniciando tarea 3 (dificultad: 4)
Iniciando tarea 5 (dificultad: 2)
Iniciando tarea 8 (dificultad: 4)
Iniciando tarea 6 (dificultad: 2)
Iniciando tarea 7 (dificultad: 2)
Iniciando tarea 12 (dificultad: 3)
Iniciando tarea 9 (dificultad: 3)
Iniciando tarea 14 (dificultad: 1)
Iniciando tarea 10 (dificultad: 2)
Iniciando tarea 13 (dificultad: 5)
Tarea 0 completada.
Iniciando tarea 11 (dificultad: 2)
Iniciando tarea 18 (dificultad: 2)
Iniciando tarea 16 (dificultad: 1)
Iniciando tarea 17 (dificultad: 1)
Iniciando tarea 19 (dificultad: 3)
Iniciando tarea 15 (dificultad: 5)
Tarea 5 completada.
Tarea 14 completada.
Tarea 17 completada.
Tarea 16 completada.
Tarea 6 completada.
Tarea 4 completada.
Tarea 7 completada.
Tarea 10 completada.
Tarea 2 completada.
Tarea 11 completada.
Tarea 18 completada.
Tarea 3 completada.
Tarea 12 completada.
Tarea 9 completada.
Tarea 19 completada.
Tarea 8 completada.
Tarea 1 completada.
Tarea 13 completada.
Tarea 15 completada.

Tarea 13 completada.
Tarea 15 completada.
Tarea 13 completada.
Tarea 13 completada.
Tarea 13 completada.
Tarea 13 completada.
Tarea 13 completada.
Tarea 13 completada.
Tarea 15 completada.

Tiempo total: 0.9949 segundos
Tareas completadas: 20
Tarea 13 completada.
Tarea 15 completada.

Tiempo total: 0.9949 segundos
Tarea 13 completada.
Tarea 15 completada.

Tarea 13 completada.
Tarea 15 completada.
Tarea 13 completada.
Tarea 13 completada.
Tarea 13 completada.
Tarea 15 completada.

Tiempo total: 0.9949 segundos
Tareas completadas: 20"

## Análisis

1.  **Por qué los Hilos son (probablemente) más rápidos en ESTE caso:**
    La tarea simulada (`time.sleep()`) es **I/O-bound** (limitada por espera, no por CPU). En Python, `time.sleep()` libera el **Global Interpreter Lock (GIL)**. Esto permite que, mientras un hilo duerme, otro hilo pueda tomar el control y ejecutarse. Aunque no es paralelismo real (solo un hilo corre a la vez), la concurrencia es muy eficiente para tareas de espera.

2.  **Por qué los Procesos son (probablemente) más lentos en ESTE caso:**
    Los procesos *sí* ofrecen **paralelismo real** (pueden correr en múltiples núcleos de CPU) y evitan el problema del GIL. Sin embargo, crear un proceso nuevo (20 veces) tiene un costo de inicialización (overhead) mucho más alto que crear un hilo. Dado que la tarea era solo "esperar" (I/O-bound), el alto costo de inicio de los procesos superó el beneficio del paralelismo.

## Conclusión: ¿Cuándo usar cada uno?

* **Usar Hilos (Threading):** Ideal para tareas **I/O-bound**. Ejemplos: esperar respuestas de red (APIs), leer/escribir archivos, esperar consultas a bases de datos. El `Lock` es esencial para evitar condiciones de carrera.

* **Usar Procesos (Multiprocessing):** Ideal para tareas **CPU-bound** (limitadas por cómputo). Ejemplos: cálculos matemáticos complejos, procesamiento de imágenes, compresión de datos. El uso de `Value` o `Queue` es necesario para compartir datos de forma segura.