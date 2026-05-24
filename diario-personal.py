from datetime import datetime
def opciones():
    print("1. Nueva entrada")
    print("2. Ver todas las entradas")
    print("3. Buscar palabra")
    print("4. Contar entradas")
    print("5. Salir")

def nueva_entrada():
    with open("diario.txt", "a") as archivo:
        print("Escriba un texto: ")
        texto = input(">> ")
        if not texto:
            print("Texto vacio. Escriba de nuevo")
            return
        hora = datetime.now().strftime("%d/%m/%Y %H:%M")
        archivo.write(f"[{hora}] {texto}\n")

    print(f"Se agrego {texto}")

def ver_entradas():
    with open("diario.txt", "r") as archivo:
        for linea in archivo:
            print(linea.strip())

def buscar_palabra():
    with open("diario.txt", "r") as archivo:
        palabra = input("Escriba la palabra: ")
        contador = 0
        for linea in archivo:
            if palabra in linea:
                contador +=1

        print(f"La palabra {palabra} tiene {contador} entradas")

def contar_entradas():
    with open("diario.txt", "r") as archivo:
        entradas = archivo.readlines()
        print(f"Hay {len(entradas)} entradas")

print("===Diario personal===")
while True:
    opciones()
    opcion = int(input("Seleccione una opcion: "))

    match opcion:
        case 1: nueva_entrada()

        case 2: ver_entradas()

        case 3: buscar_palabra()

        case 4: contar_entradas()

        case 5: 
            print("Saliendo de diario...") 
            break

        case _: print("Opcion invalida")
