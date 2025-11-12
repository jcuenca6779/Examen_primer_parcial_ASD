# Examen Práctico - Sistemas Distribuidos

Este repositorio implementa un sistema distribuido simple en Python, aplicando conceptos de procesos, hilos, sincronización y almacenamiento distribuido con Docker y MongoDB.

## Parte 1: Procesamiento Distribuido (Procesos vs Hilos)

Se implementó un `TaskProcessor` que ejecuta 20 tareas simuladas (I/O-bound) usando dos enfoques:

1.  **Hilos (Threads):** Se usa `threading.Thread`. Para evitar condiciones de carrera al actualizar el contador global, se implementó un `threading.Lock()`. La sección crítica (donde se incrementa `self.tasks_completed_threads`) está protegida por este lock.
2.  **Procesos (Processes):** Se usa `multiprocessing.Process`. La comunicación del resultado se realiza mediante memoria compartida segura, específicamente `multiprocessing.Value('i', 0)`.

### Ejecución (Parte 1)

1.  Asegúrate de tener Python 3.
2.  Navega a la carpeta `part1-processes-threads/`.
3.  Ejecuta el script:
    bash
    python task_processor.py

### Análisis de Resultados (Parte 1)

El análisis detallado se encuentra en `part1-processes-threads/results_analysis.md`.

## Parte 2: Almacenamiento Distribuido (MongoDB en Docker)

Se implementó un sistema de almacenamiento que distribuye documentos entre 2 nodos de MongoDB.

* **Infraestructura:** Se usa `docker-compose.yml` para orquestar 3 contenedores: `mongo1`, `mongo2` y `app`.
* **Distribución:** La clase `DistributedStorage` se conecta a ambos nodos. Al insertar, usa `hash(doc_id) % 2` para decidir en qué nodo guardar el documento.
* **Búsqueda:** La función `find_document` consulta *todos* los nodos hasta encontrar el documento.

### Ejecución (Parte 2)

1.  Asegúrate de tener Docker y Docker Compose instalados.
2.  Navega a la carpeta `part2-distributed-storage/`.
3.  Levanta los servicios:
    bash
    docker-compose up --build

4.  El script `storage_system.py` se ejecutará automáticamente, insertando 100 documentos y mostrando las estadísticas.
5.  Para limpiar todo:
    bash
    docker-compose down -v

## Explicación de Condiciones de Carrera 

Las condiciones de carrera ocurren cuando múltiples hilos/procesos intentan modificar un recurso compartido al mismo tiempo, llevando a resultados impredecibles. Así se evitaron:


## Para Hilos (threading): Se usó un threading.Lock().

Cualquier hilo que intente modificar el contador self.tasks_completed_threads debe primero "adquirir" el lock.

Mientras un hilo tiene el lock, ningún otro hilo puede entrar en esa sección de código (la "sección crítica").

El bloque with self.thread_lock: en el código asegura que el lock se adquiera y se libere automáticamente, protegiendo la operación self.tasks_completed_threads += 1.


## Para Procesos (multiprocessing): Se usó multiprocessing.Value().

Este objeto especial está diseñado para ser compartido de forma segura entre procesos.

Internamente, Value ya incluye un mecanismo de lock.

Al usar with self.tasks_completed_processes.get_lock():, nos aseguramos de que solo un proceso a la vez pueda modificar el value (shared_counter.value += 1), evitando conflictos.


## Conclusiones sobre Conceptos Aplicados 

Procesos vs. Hilos:  La lección más importante es que "paralelismo" no siempre significa "más rápido". La elección correcta depende del tipo de tarea. Los Hilos son superiores para tareas I/O-bound (esperas de red, disco) debido a su bajo costo. Los Procesos son la elección correcta para tareas CPU-bound (cálculos matemáticos, procesamiento de datos) donde el GIL de Python sería un cuello de botella.

Sincronización: La sincronización (usando Locks o Value) es crítica pero costosa. Introduce un cuello de botella (serializa el acceso), pero es absolutamente necesaria para garantizar la integridad de los datos. Sin ella, el contador final de tareas completadas habría sido incorrecto.

Almacenamiento Distribuido: Levantar múltiples instancias de MongoDB con Docker fue trivial. La verdadera complejidad radica en la lógica de distribución de datos (sharding). Nuestro método hash(id) % N es simple pero efectivo para distribuir la carga. La búsqueda distribuida (find_document) demuestra el costo de este sistema: para encontrar un dato, debemos consultar todos los nodos, lo cual es más lento que en un sistema centralizado.