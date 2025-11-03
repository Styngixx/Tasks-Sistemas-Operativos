import time
import random

class Proceso:
    def __init__(self, nombre):
        self.nombre = nombre
        self.estado = "Nuevo"

    def cambiar_estado(self, nuevo_estado):
        self.estado = nuevo_estado
        print(f"🔄 Proceso {self.nombre} ahora está {self.estado}")

    def ejecutar(self):
        self.cambiar_estado("Listo")
        print(f"⏳ Proceso {self.nombre} esperando su turno...")
        time.sleep(random.randint(1, 3))  # Simula espera

        self.cambiar_estado("Ejecutándose")
        time.sleep(random.randint(2, 5))  # Simula ejecución

        self.cambiar_estado("Esperando")
        time.sleep(random.randint(1, 3))  # Simula espera de E/S

        self.cambiar_estado("Terminado")
        print(f"✅ Proceso {self.nombre} ha terminado.\n")

# Crear procesos
procesos = [Proceso(f"P{i}") for i in range(1, 6)]

# Ejecutar los procesos
for proceso in procesos:
    proceso.ejecutar()
