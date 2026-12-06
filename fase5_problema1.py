# PROBLEMA 1: NIVEL DE COMPROMISO DE CLIENTES
# Curso: Fundamentos de Programación
# Código: 213022
# UNAD
#SOFIA LOPEZ OSPINA

# Funcion para calcular el nivel de compromiso
def clasificar_compromiso(duracion, clics):

    if duracion > 180 and clics > 8:
        return "Alto"

    elif duracion < 60 or clics < 3:
        return "Bajo"

    else:
        return "Medio"

# Matriz con los datos de las sesiones de clientes
sesiones = [
    ["CLI001", 240, 12],
    ["CLI002", 45, 5],
    ["CLI003", 120, 6],
    ["CLI004", 200, 4],
    ["CLI005", 50, 2]
]

# Funcion para generar el informe
def generar_informe(matriz):

    print("\nINFORME DE COMPROMISO DE CLIENTES")
    print("-----------------------------------------------")
    print("ID DEL CLIENTE       CLASIFICACION")

    for fila in matriz:

        id_cliente = fila[0]
        duracion = fila[1]
        clics = fila[2]

        clasificacion = clasificar_compromiso(
            duracion, clics
        )

        print(id_cliente, "             ", clasificacion)

# Programa principal
generar_informe(sesiones)
