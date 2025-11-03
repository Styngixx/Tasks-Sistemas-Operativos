import threading
import time

# Simulación de un proceso largo
def proceso_1():
    print("Proceso 1 iniciado.")
    time.sleep(3)  # Simulamos que el proceso tarda 3 segundos
    print("Proceso 1 finalizado.")

def proceso_2():
    print("Proceso 2 iniciado.")
    time.sleep(2)  # Simulamos que el proceso tarda 2 segundos
    print("Proceso 2 finalizado.")

def proceso_3():
    print("Proceso 3 iniciado.")
    time.sleep(4)  # Simulamos que el proceso tarda 4 segundos
    print("Proceso 3 finalizado.")

def proceso_4():
    print("Proceso 4 iniciado.")
    time.sleep(5) 
    print("Proceso 4 finalizado")

# Crear los hilos (procesos)
hilo1 = threading.Thread(target=proceso_1)
hilo2 = threading.Thread(target=proceso_2)
hilo3 = threading.Thread(target=proceso_3)
hilo4 = threading.Thread(target=proceso_4)

# Iniciar los hilos
hilo1.start()
hilo2.start()
hilo3.start()
hilo4.start()

# Esperar a que todos los hilos terminen
hilo1.join()
hilo2.join()
hilo3.join()
hilo4.join()

print("Todos los procesos han finalizado.")

