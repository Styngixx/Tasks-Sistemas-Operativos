import time
import random

class Proceso:
    def __init__(self, nombre, rafagas):
        self.nombre = nombre
        self.rafagas = rafagas  # lista con las ráfagas alternando CPU/E/S

    def ejecutar(self):
        print(f"\nIniciando {self.nombre}...\n")
        for i, (tipo, duracion) in enumerate(self.rafagas, start=1):
            if tipo == "CPU":
                print(f"➡️ {self.nombre} en ráfaga de CPU ({duracion} seg)...")
            else:
                print(f"⏳ {self.nombre} esperando E/S ({duracion} seg)...")

            time.sleep(duracion)  # simulamos el tiempo real
            print(f"✔️ {tipo} {i} de {self.nombre} completada.\n")

        print(f"✅ {self.nombre} ha finalizado.\n")

# Definir las ráfagas (tipo, duración en seg)
# Un proceso alterna: CPU → E/S → CPU → E/S → ...
rafagas_proceso = [
    ("CPU", random.randint(1, 3)),
    ("E/S", random.randint(1, 2)),
    ("CPU", random.randint(2, 4)),
    ("E/S", random.randint(1, 2)),
    ("CPU", random.randint(1, 3)),
]

# Crear y ejecutar el proceso
p1 = Proceso("Proceso P0", rafagas_proceso)
p1.ejecutar()
