#bucles anidados, tablas y patrones utiles.

#porque anidar?

#cuando los ejercicios o el problema que tenemos que solucionar requiere que hagamos multiples iteracciones sonbre un valor que ya se esta iterando, tenemos que anidar.

# for i in range (1 , 11):
#     for j in range (1, 11):
#         print(i * j, end="\t")
#     print()

# for i in range (1 , 11):
#     for j in range (1, 11):
#         print(f"{i} x {j} = {i}*{j})
#     print()

# for fila in range(1, 4):
#     for col in range(1, 4):
#         print(f"({fila}, {col})", end= "")
#     print() 

#rectangulo de asteriscos al que le vamos a pasar alto x ancho
# alto = int(input("ingrese el valor del alto: "))
# ancho = int(input("ingrese el valor del ancho: "))

# for i in range(alto):
#     fila = ""
#     for j in range(ancho):
#         fila = fila + "*"
#     print(fila)

# n = 16
# for i in range(1, n+1):
#     linea = ""
#     for j in range(i):
#         linea = linea + "#"
#     print(linea)

# n = 16
# for i in range(1, n+1):
#     espacios = ""
#     signos = ""
#     for e in range(n - i):
#         espacios =  espacios + " "
#     for s in range(i):
#         signos = signos + "#"
#     print(espacios + signos)

while True:
    print("\n1) ver tabla de multiplicar NxM")
    print("0) salir")
    op = input("opcion: ").strip()
    if op == "0":
        print("suerte, mi papacho")
        break
    elif op == "1":
        n = int(input("ingrese las filas (N)"))
        m = int(input("ingrese las filas (M)"))
        for i in range (1, n+1):
            for j in range(1, m+1):
                print(i*j, end="\t")
            print()
    else:
        print("invalida")