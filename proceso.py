import threading
import time

# Definir el quantum de tiempo (en segundos)
quantum = 2 

# Lista de procesos simulados
procesos = []

# Función para simular un proceso con tiempo de ejecución variable
def proceso(nombre, tiempo):
    print(f"Proceso {nombre} iniciado.")
    tiempo_restante = tiempo
    
    # Ejecutar hasta que el proceso termine
    while tiempo_restante > 0:
        if tiempo_restante > quantum:
            print(f"Proceso {nombre} ejecutándose por {quantum} segundos.")
            time.sleep(quantum)  # Simula el tiempo de ejecución del proceso
            tiempo_restante -= quantum
        else:
            print(f"Proceso {nombre} ejecutándose por {tiempo_restante} segundos.")
            time.sleep(tiempo_restante)  # Simula el último tramo del proceso
            tiempo_restante = 0  # El proceso termina
        
        # Simulamos la interrupción para dar tiempo a otros procesos
        print(f"Proceso {nombre} interrumpido, esperando su siguiente turno.")
    
    print(f"Proceso {nombre} finalizado.")

# Crear los hilos para cada proceso
def crear_procesos():
    # Definir los tiempos de ejecución de los procesos
    procesos.append(threading.Thread(target=proceso, args=("A", 6)))  # Proceso A que necesita 6 segundos
    procesos.append(threading.Thread(target=proceso, args=("B", 4)))  # Proceso B que necesita 4 segundos
    procesos.append(threading.Thread(target=proceso, args=("C", 5)))  # Proceso C que necesita 5 segundos

# Iniciar los procesos en un ciclo de tiempo compartido
def iniciar_sistema():
    crear_procesos()  # Crear todos los procesos
    for p in procesos:
        p.start()  # Iniciar todos los procesos
    
    # Esperar a que todos los procesos terminen
    for p in procesos:
        p.join()

    print("Todos los procesos han finalizado.")

# Programa principal
if __name__ == "__main__":
    iniciar_sistema()
