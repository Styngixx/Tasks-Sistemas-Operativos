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

# Creamos 2 procesos (sin multiproceso, se ejecutan uno después del otro)
p1 = Proceso("Proceso P1", 3)
p2 = Proceso("Proceso P2", 4)

# Ejecución secuencial
p1.ejecutar()
p2.ejecutar()


