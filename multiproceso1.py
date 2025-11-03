import multiprocessing
import time

def proceso_1(queue):
    print("Proceso 1 iniciado.")
    time.sleep(3)
    queue.put("Proceso 1 finalizado.")

def proceso_2(queue):
    print("Proceso 2 iniciado.")
    time.sleep(2)
    queue.put("Proceso 2 finalizado.")

def proceso_3(queue):
    print("Proceso 3 iniciado.")
    time.sleep(4)
    queue.put("Proceso 3 finalizado.")

def proceso_4(queue):
    print("Proceso 4 iniciado.")
    time.sleep(5)
    queue.put("Proceso 4 finalizado.")

def proceso_5(queue):
    print("Proceso 5 iniciado.")
    time.sleep(1)
    queue.put("Proceso 5 finalizado.")

if __name__ == "__main__":
    # Crear una cola para comunicar los procesos
    queue = multiprocessing.Queue()

    # Crear los procesos
    p1 = multiprocessing.Process(target=proceso_1, args=(queue,))
    p2 = multiprocessing.Process(target=proceso_2, args=(queue,))
    p3 = multiprocessing.Process(target=proceso_3, args=(queue,))
    p4 = multiprocessing.Process(target=proceso_4, args=(queue,))
    p5 = multiprocessing.Process(target=proceso_5, args=(queue,))

    # Iniciar los procesos
    p1.start()
    p2.start()
    p3.start()
    p4.start()
    p5.start()

    # Esperar a que todos los procesos terminen
    p1.join()
    p2.join()
    p3.join()
    p4.join()
    p5.join()

    
    # Obtener los resultados de los procesos
    while not queue.empty():
        print(queue.get())

    print("Todos los procesos han finalizado.")

