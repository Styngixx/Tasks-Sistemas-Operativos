import time

class Proceso:
    def __init__(self, nombre, duracion):
        self.nombre = nombre
        self.duracion = duracion

    def ejecutar(self):
        print(f"➡️ Iniciando {self.nombre}...")
        for i in range(1, self.duracion + 1):
            print(f"{self.nombre} ejecutando... {i} seg")
            time.sleep(1)  # Simula trabajo de 1 segundo
        print(f"✅ {self.nombre} ha terminado.\n")

# Crear 5 procesos con diferentes duraciones
procesos = [
    Proceso("Proce1", 2),
    Proceso("Proce2", 3),
    Proceso("Proce3", 1),
    Proceso("Proce4", 4),
    Proceso("Proce5", 2),
]

# Ejecutarlos uno por uno
for proceso in procesos:
    proceso.ejecutar()
