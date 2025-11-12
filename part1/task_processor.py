import multiprocessing
import threading
import time
import random

#Se deja afuera de la clase para evitar problemas de serialización con multiprocessing
def process_task_process(task_id, difficulty,shared_value):
        print(f"Iniciando tarea {task_id} (dificultad: {difficulty})")
        time.sleep(difficulty * 0.1) # Simulación de trabajo
        
        # Usamos el lock del Value compartido para seguridad
        with shared_value.get_lock():
            shared_value.value += 1
            print(f"Tarea {task_id} completada.")


class TaskProcessor:
    def __init__(self):
        # Valor 'i' (integer) compartido para procesos, inicializado en 0
        self.tasks_completed_processes = multiprocessing.Value('i', 0)
        
        # Contador simple para hilos y el Lock para protegerlo
        self.tasks_completed_threads = 0
        self.thread_lock = threading.Lock()

    #Implementación para Hilos (Threads)

    def process_task_thread(self, task_id, difficulty):

        print(f"Iniciando tarea {task_id} (dificultad: {difficulty})")
        time.sleep(difficulty * 0.1) # Simulación de trabajo I/O
        
        # Inicio de la sección crítica (evita condición de carrera)
        with self.thread_lock:
            self.tasks_completed_threads += 1
            print(f"Tarea {task_id} completada.")
        # Fin de la sección crítica

    def run_with_threads(self, tasks):
        print("\nEjecutando con Hilos")
        self.tasks_completed_threads = 0 # Reiniciar contador
        threads = []
        
        start_time = time.time()

        for i, (task_id, difficulty) in enumerate(tasks):
            # Creamos un hilo para cada tarea
            t = threading.Thread(target=self.process_task_thread, args=(task_id, difficulty))
            threads.append(t)
            t.start()

        # Esperamos a que todos los hilos terminen
        for t in threads:
            t.join()

        end_time = time.time()
        
        print(f"\nTiempo total: {end_time - start_time:.4f} segundos")
        print(f"Tareas completadas: {self.tasks_completed_threads}")

    #Implementación para Procesos
    def run_with_processes(self, tasks):
        print("\nEjecutando con Procesos")
        self.tasks_completed_processes.value = 0 # Reiniciar contador
        processes = []
        
        start_time = time.time()

        for i, (task_id, difficulty) in enumerate(tasks):
            # Creamos un proceso para cada tarea
            p = multiprocessing.Process(
                target=process_task_process, 
                args=(task_id, difficulty, self.tasks_completed_processes)
                )
            processes.append(p)
            p.start()

        # Esperamos a que todos los procesos terminen
        for p in processes:
            p.join()

        end_time = time.time()
        
        print(f"\nTiempo total: {end_time - start_time:.4f} segundos")
        print(f"Tareas completadas: {self.tasks_completed_processes.value}")


#Bloque principal para ejecutar el script
if __name__ == "__main__":
    
    # Generar 20 tareas con dificultad aleatoria (1-5)
    TASKS_COUNT = 20
    tasks = [(i, random.randint(1, 5)) for i in range(TASKS_COUNT)]
    
    processor = TaskProcessor()
    
    # Ejecutar con hilos
    processor.run_with_threads(tasks)
    
    # Ejecutar con procesos
    processor.run_with_processes(tasks)