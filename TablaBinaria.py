sel = input("Seleccione el operador (^, v, >, <>, XOR, ¬) y -1 para terminar: ").strip().upper()

while sel != "-1":
    match sel:

        case "^":
            p = input("Ingrese el valor de p (V/F): ").strip().upper()
            q = input("Ingrese el valor de q (V/F): ").strip().upper()
            while (p != "V" and p != "F") or (q != "V" and q != "F"):
                print("Entrada no valida")
                p = input("Ingrese el valor de p (V/F): ").strip().upper()
                q = input("Ingrese el valor de q (V/F): ").strip().upper()               

            if p == "V" and q == "V":
                print("P ^ q = V")
            else:
                print("p ^ q = F") 

        case "v":
            p = input("Ingrese el valor de p (V/F): ").strip().upper()
            q = input("Ingrese el valor de q (V/F): ").strip().upper()

            while (p != "V" and p != "F") or (q != "V" and q != "F"):       
                print("Entrada no válida")
                p = input("Ingrese el valor de p (V/F): ").strip().upper()
                q = input("Ingrese el valor de q (V/F): ").strip().upper()

            if p == "V" or q == "V":
                print("p v q = V")
            else:
                print("p v q = F")
       
        case "V":
            p = input("Ingrese el valor de p (V/F): ").strip().upper()
            q = input("Ingrese el valor de q (V/F): ").strip().upper()

            while (p != "V" and p != "F") or (q != "V" and q != "F"):       
                print("Entrada no válida")
                p = input("Ingrese el valor de p (V/F): ").strip().upper()
                q = input("Ingrese el valor de q (V/F): ").strip().upper()

            if p == "V" or q == "V":
                print("p v q = V")
            else:
                print("p v q = F")     

        case ">":
            p = input("Ingrese el valor de p (V/F): ").strip().upper()
            q = input("Ingrese el valor de q (V/F): ").strip().upper()

            while (p != "V" and p != "F") or (q != "V" and q != "F"):       
                print("Entrada no válida")
                p = input("Ingrese el valor de p (V/F): ").strip().upper()
                q = input("Ingrese el valor de q (V/F): ").strip().upper()

            if p == "V" and q == "F":
                print("p > q = F")
            else:
                print("p > q = V")

        case "<>":
            p = input("Ingrese el valor de p (V/F): ").strip().upper()
            q = input("Ingrese el valor de q (V/F): ").strip().upper()

            while (p != "V" and p != "F") or (q != "V" and q != "F"):       
                print("Entrada no válida")
                p = input("Ingrese el valor de p (V/F): ").strip().upper()
                q = input("Ingrese el valor de q (V/F): ").strip().upper()

            if p == q:
                print("p <> q = V")
            else:
                print("p <> q = F")

        case "XOR":
            p = input("Ingrese el valor de p (V/F): ").strip().upper()
            q = input("Ingrese el valor de q (V/F): ").strip().upper()

            while (p != "V" and p != "F") or (q != "V" and q != "F"):       
                print("Entrada no válida")
                p = input("Ingrese el valor de p (V/F): ").strip().upper()
                q = input("Ingrese el valor de q (V/F): ").strip().upper()

            if p == q:
                print("p XOR q = F")
            else:
                print("p XOR q = v")

        case"¬":
            p = input("Ingrese el valor de p (V/F): ").strip().upper()
            q = input("Ingrese el valor de q (V/F): ").strip().upper()
            while (p != "V" and p != "F") or (q != "V" and q != "F"):
                print("Entrada no valida")
                p = input("Ingrese el valor de p (V/F): ").strip().upper()
                q = input("Ingrese el valor de q (V/F): ").strip().upper()

            neg = input("Introduzca la variable que se va a negar: ")
            while neg != "p" and neg != "q":
                print("Seleccion erronea")
                neg = input("Introduzca la variable que se va a negar: ")
            if neg == "p":
                if p == "V":
                    p = "F"
                else:
                    p = "V"
                print(f"¬p = {p}")
            if neg == "q":
                if q == "V":
                    q = "F"
                else:
                    q = "V"
                print(f"¬q = {q}")

        case "-1":  
            break
          
        case _:
            print("Operador no válido")
        
    sel = input("Seleccione el operador (^, v, >, <>, XOR, ¬) y -1 para terminar: ").strip()

print("Fin del programa")