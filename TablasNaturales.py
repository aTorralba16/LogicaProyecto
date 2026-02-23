p = input("Ingrese la primera proposición p: ").strip()
q = input("Ingrese la segunda proposición q: ").strip()
sel = input("Seleccione el operador (^, v, >, <>, XOR, ¬) y -1 para terminar: ").strip().upper()

while sel != "-1":
    match sel:
        case "^":
            print(f"{p} y {q}")

        case "v":
            print(f"{p} o {q}") 

        case "V":
            print(f"{p} o {q}")
            
        case ">":
            print(f"Si {p} entonces {q}")   

        case "<>":
            print(f"{p} si y solo si {q}")

        case "XOR":
            print(f"O {p} o {q}")   
        
        case "¬":
            neg = input("Introduzca la variable que se va a negar: ")
            while neg != "p" and neg != "q":
                print("Seleccion erronea")
                neg = input("Introduzca la variable que se va a negar: ")
            if neg == "p":
                print(f"No {p}")
            else:
                print(f"No {q}")

        case "-1":  
            break
          
        case _:
            print("Operador no válido")
        
    sel = input("Seleccione el operador (^, v, >, <>, XOR) y -1 para terminar: ").strip()

print("Fin del programa")