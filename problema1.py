import multiprocessing
import time
import random

# Definimos una función que simulará un proceso
def tarea_proceso(nombre):
    print(f"🔹 {nombre} -> Estado: Nuevo")
    time.sleep(1)

    print(f"🔹 {nombre} -> Estado: Listo (esperando CPU)")
    print(f"✅ {nombre} -> Estado: Ejecutándose")
    tiempo_ejecucion = random.randint(2, 5)
    time.sleep(tiempo_ejecucion)

    print(f"⏳ {nombre} -> Estado: Esperando (operación de E/S)")
    time.sleep(random.randint(1, 3))

    print(f"🏁 {nombre} -> Estado: Terminado\n")

# Programa principal
if __name__ == "__main__":
    procesos = []

    # Crear 3 procesos
    for i in range(1, 5):
        p = multiprocessing.Process(target=tarea_proceso, args=(f"Proceso {i}",))
        procesos.append(p)
        p.start()  # Inicia el proceso

    # Esperamos a que todos terminen
    for p in procesos:
        p.join()

    print("✅ Todos los procesos han finalizado correctamente.")
