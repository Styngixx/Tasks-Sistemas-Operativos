import time
import random

class Proceso:
    def __init__(self, nombre, tiempo):
        self.nombre = nombre
        self.tiempo_restante = tiempo  # Tiempo total que necesita el proceso para completarse

    def ejecutar(self, quantum):
        if self.tiempo_restante > 0:
            # Determina cuánto tiempo se ejecutará en este turno (máximo el quantum)
            tiempo_a_ejecutar = min(self.tiempo_restante, quantum)
            self.tiempo_restante -= tiempo_a_ejecutar  # Reduce el tiempo restante
            print(f"⚙️ Proceso {self.nombre} ejecutado por {tiempo_a_ejecutar} segundos. Tiempo restante: {self.tiempo_restante}")
            time.sleep(tiempo_a_ejecutar)  # Simula la ejecución real

        if self.tiempo_restante == 0:
            print(f"✅ Proceso {self.nombre} ha terminado.")

# Crear procesos con tiempos de ejecución aleatorios entre 3 y 10 segundos
procesos = [Proceso(f"P{i}", random.randint(3, 10)) for i in range(1, 6)]

# Simulación del algoritmo Round Robin
quantum = 3  # Tiempo máximo que cada proceso puede usar por turno

print("🔁 Iniciando planificación Round Robin...\n")
while procesos:
    for proceso in list(procesos):  # Usamos una copia de la lista para evitar errores al eliminar
        proceso.ejecutar(quantum)
        if proceso.tiempo_restante == 0:
            procesos.remove(proceso)  # Elimina el proceso si ya terminó

print("\n🎉 Todos los procesos han finalizado.")
