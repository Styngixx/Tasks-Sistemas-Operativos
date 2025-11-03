import threading
import time

lockA = threading.Lock()
lockB = threading.Lock()
lockC = threading.Lock()
lockD = threading.Lock()

def proceso1():
    with lockA:
        print("Proceso 1 bloqueó Recurso A")
        time.sleep(1)
        with lockB:
            print("Proceso 1 bloqueó Recurso B")
    print("Proceso 1 liberó ambos recursos")

def proceso2():
    with lockA:
        print("Proceso 2 bloqueó Recurso A")
        time.sleep(1)
        with lockB:
            print("Proceso 2 bloqueó Recurso B")
    print("Proceso 2 liberó ambos recursos")

def proceso3():
    with lockC:
        print("Proceso 3 bloqueó Recurso C")
        time.sleep(1)
        with lockD:
            print("Proceso 3 bloqueó Recurso D")
    print("Proceso 3 liberó ambos recursos")

def proceso4():
    with lockC:
        print("Proceso 4 bloqueó Recurso C")
        time.sleep(1)
        with lockD:
            print("Proceso 4 bloqueó Recurso D")
    print("Proceso 4 liberó ambos recursos")

# Ejecutar procesos secuencialmente
t1 = threading.Thread(target=proceso1)
t1.start()
t1.join()

t2 = threading.Thread(target=proceso2)
t2.start()
t2.join()

t3 = threading.Thread(target=proceso3)
t3.start()
t3.join()

t4 = threading.Thread(target=proceso4)
t4.start()
t4.join()
