import time  # Para simular el tiempo de ejecución
import random  # Para asignar prioridades aleatorias

# Clase que representa un proceso con prioridad
class Proceso:
    def __init__(self, nombre, prioridad):
        self.nombre = nombre
        self.prioridad = prioridad  # Cuanto mayor el número, mayor la prioridad

    def ejecutar(self):
        print(f"⚙️ Proceso {self.nombre} con prioridad {self.prioridad} está ejecutándose...")
        time.sleep(random.randint(2, 4))  # Simula el tiempo de ejecución
        print(f"✅ Proceso {self.nombre} ha terminado.\n")

# Crear una lista de procesos con prioridades aleatorias entre 1 y 5
procesos = [Proceso(f"P{i}", random.randint(1, 5)) for i in range(1, 6)]

# Mostrar las prioridades asignadas antes de ordenar
print("📋 Prioridades asignadas:")
for p in procesos:
    print(f"{p.nombre}: prioridad {p.prioridad}")
print("\n🔽 Ordenando procesos por prioridad...\n")

# Ordenar procesos por prioridad (de mayor a menor)
procesos.sort(key=lambda x: x.prioridad, reverse=True)

# Ejecutar los procesos en orden de prioridad
for proceso in procesos:
    proceso.ejecutar()

print("🎉 Todos los procesos han sido ejecutados según su prioridad.")
