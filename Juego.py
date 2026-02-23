#Importaciones
import time
import os
import threading

#Definicion de funciones
def val():
    while True:
        val = input("Ingrese el valor (0/1): ")
        if val == "1":
            return True
        elif val == "0":
            return False
        else:
            print("Entrada no valida")

def fand(a, b):
    return a and b

def fnor(a, b):
    return a or b

def fent(a, b):
    return (not a) or b

def fdc(a, b):
    return a == b

def oexc(a, b):
    return a != b

d_op = {
    "^": fand,
    "v": fnor,
    "V": fnor,
    ">": fent,
    "<>": fdc,
    "XOR": oexc
}

def limpiar():
    os.system('cls' if os.name == 'nt' else 'clear')


def facil():
    ban = False
    turno = 1
    limite = 180

    def tiempo():
        time.sleep(limite)
        print("\nTiempo agotado, fin del juego")
        os._exit(0)
    hilo = threading.Thread(target=tiempo, daemon=True)

    op = input("Ingrese la proposicion de la manera ( x op x ): ").upper().strip()
    op = op.replace("(", " ( ").replace(")", " ) ")
    op = op.split()
    oplis = [x for x in op if x not in ("(",")")]
        
    while len(oplis) != 3:
        print("Entrada incorrecta")
        op = input("Ingrese la proposicion de la manera ( x op x ): ").upper().strip()
        op = op.replace("(", " ( ").replace(")", " ) ")
        op = op.split()
        oplis = [x for x in op if x not in ("(",")")]

    limpiar()
    op1 = oplis[1]

    hilo.start()
    while ban == False:
        f1 = time.time()
        a = val()
        b = val()
        res = d_op[op1](a,b)
        print(res)

        r1 = input("Ingrese el operador 1: ").strip().upper()
        if r1 == op1:
            f2 = time.time()
            tiempo_usado = f2 - f1
            print("Felicidades usted gano")
            ban = True
            print(f"En {turno} turnos")
            print(f"Tiempo utilizado {tiempo_usado}")
        else:
            print("Respuesta incorrecta")
            abnd = input("Desea abandonar?(Y/N): ").strip().upper()
            if abnd == "Y":
                print("Respuestas correctas:")
                print(op1)
                ban = True
            else:
                turno += 1

def normal():
    ban = False
    turno = 1
    limite = 100

    def tiempo():
        time.sleep(limite)
        print("\nTiempo agotado, fin del juego")
        os._exit(0)
    hilo = threading.Thread(target=tiempo, daemon=True)

    op = input("Ingrese la proposicion de la manera ( x op x ) op ( x op x ): ").upper().strip()
    op = op.replace("(", " ( ").replace(")", " ) ")
    op = op.split()
    oplis = [x for x in op if x not in ("(",")")]

    while len(oplis) != 7:
        print("Entrada incorrecta")
        op = input("Ingrese la proposicion de la manera ( x op x ) op ( x op x ): ").upper().strip()
        op = op.replace("(", " ( ").replace(")", " ) ")
        op = op.split()
        oplis = [x for x in op if x not in ("(",")")]

    op1 = oplis[1]
    op2 = oplis[3]
    op3 = oplis[5]
    limpiar()

    hilo.start()
    while ban == False:
        f1 = time.time()
        hilo.start()
        a = val()
        b = val()
        c = val()
        d = val()
        rop1 = d_op[op1](a,b)
        rop3 = d_op[op3](c,d)
        rop2 = d_op[op2](rop1,rop3)
        print(rop2)
        
        r1 = input("Ingrese el operador 1: ").strip().upper()
        r2 = input("Ingrese el operador 2: ").strip().upper()
        r3 = input("Ingrese el operador 3: ").strip().upper()

        if r1 == op1 and r2 == op2 and r3 == op3:
            f2 = time.time()
            tiempo_usado = f2 - f1
            print("Felicidades usted gano")
            ban = True
            print(f"En {turno} turnos")
            print(f"Tiempo utilizado {tiempo_usado}")
        else:
            print("Respuestas incorrectas")
            abnd = input("Desea abandonar?(Y/N): ").strip().upper()
            if abnd == "Y":
                print("Respuestas correctas:")
                print(op1)
                print(op2)
                print(op3)
                ban = True
            else:
                turno += 1

if __name__ == "_main_":
    print("Juego de operadores lógicos")
    print("Dificultad: F (fácil) | N (normal)")
    dif = input("Ingrese dificultad: ").strip().upper()
    while dif not in ("F", "N"):
        print("Entrada incorrecta")
        dif = input("Ingrese dificultad: ").strip().upper()
    if dif == "F":
        facil()
    elif dif == "N":
        normal()