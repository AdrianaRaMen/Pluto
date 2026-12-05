"""Proyecto Pluto.

Herramienta de organización de finanzas personales.
El programa permite registrar un ingreso y un gasto, y después elegir
qué información quiere ver el usuario.
"""

# pandas: biblioteca para manejar datos en forma de tabla (DataFrame).
# En Pluto se usa para guardar el historial de ingresos y gastos en
# archivos CSV y cargarlo al iniciar, para no perder los datos al cerrar.
# Funciones usadas y su documentación:
# pd.DataFrame (crea la tabla a partir de las listas):
# https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html
# DataFrame.to_csv (guarda la tabla en un archivo CSV):
# https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.to_csv.html
# pd.read_csv (lee un archivo CSV y lo convierte en tabla):
# https://pandas.pydata.org/docs/reference/api/pandas.read_csv.html
# Series.to_list (convierte una columna de la tabla en lista):
# https://pandas.pydata.org/docs/reference/api/pandas.Series.to_list.html

import pandas as pd
from funciones_archivos import abrir_archivo, verificar_existencia

dinero_total = 0
lista_ingresos = []
lista_gastos = []
lista_categoria_gastos = []


RUTA_MOVIMIENTOS = "./datos/movimientos.txt"
RUTA_RESUMEN = "./datos/resumen.txt"
matriz = [
    lista_gastos, lista_categoria_gastos
]


def registrar_ingreso():
    """Registra un ingreso que captura el usuario.

    Pide la cantidad y la fuente del dinero. Agrega la cantidad a
    lista_ingresos, la suma a dinero_total y la guarda en el archivo
    de movimientos. Regresa una tupla con la cantidad y el origen.
    """
    global dinero_total

    ingreso = pedir_cantidad("Dinero que se recibió: $")
    origen = validar_texto(
        input("Fuente de la que se obtuvo ese dinero: "))

    # Registrar ingreso
    lista_ingresos.append(ingreso)
    dinero_total += ingreso

    guardar_movimiento("ingreso", ingreso, origen)
    return ingreso, origen


def registrar_gasto():
    """Registra un gasto que captura el usuario.

    Pide la cantidad y la categoría. Agrega el gasto y su categoría a
    la matriz, lo resta de dinero_total y lo guarda en el archivo de
    movimientos. Regresa una tupla con la cantidad y la categoría.
    """
    global dinero_total

    gasto = pedir_cantidad("Dinero que se gastó: $")
    categoria = input("Categoría (comida, transporte, escuela, salud, "
                      "entretenimiento, vivienda, gustos): ")
    categoria = validar_categoria(categoria)

    # Registrar gasto
    matriz[0].append(gasto)
    matriz[1].append(categoria)

    dinero_total -= gasto

    guardar_movimiento("gasto", gasto, categoria)
    return gasto, categoria


def calcular_dinero_disponible(total_ingresos, total_gastos):
    """Regresa la diferencia entre el total de ingresos y de gastos."""
    dinero_disponible = total_ingresos - total_gastos
    return dinero_disponible


def mostrar_movimiento(cantidad, origen):
    """Muestra la cantidad y el origen de un movimiento.

    También muestra el dinero total actualizado después del movimiento.
    """
    print("Movimiento: ", formatear_dinero(cantidad))
    print("Origen: ", str(origen).capitalize())
    print("Dinero total: ", formatear_dinero(dinero_total))
    print()


def mostrar_historial():
    """Muestra el historial completo de ingresos y gastos.

    Imprime las listas de ingresos, gastos y categorías, el dinero
    disponible con un mensaje sobre la situación del usuario y los
    movimientos guardados en el archivo.
    """
    print("Total de ingresos: ", lista_ingresos)
    print("Total de gastos: ", matriz[0])
    print("Categorías de los gastos: ", matriz[1])
    print("Dinero disponible: ", formatear_dinero(dinero_total))
    mostrar_mensaje_dinero(dinero_total)
    print()

    mostrar_movimientos_guardados()


def validar_cantidad(cantidad):
    """Regresa True si la cantidad es mayor a cero; si no, False."""
    if cantidad > 0:
        return True
    else:
        return False


# str.isdigit: regresa True si todos los caracteres son dígitos.
# https://docs.python.org/3/builtins/stdtypes.html#str.isdigit
def es_numero(texto):
    """Regresa True si el texto es un número sin signo.

    Acepta solo dígitos con, como máximo, un punto decimal (por
    ejemplo, 110 o 34.7). Rechaza letras, signos y texto vacío.
    """
    texto = texto.strip()
    if texto.count(".") > 1:
        return False
    return texto.replace(".", "", 1).isdigit()


def pedir_cantidad(mensaje):
    """Pide una cantidad al usuario hasta que sea válida.

    Recibe el mensaje que se muestra al pedir el dato. Vuelve a pedirlo
    mientras no sea un número mayor a cero y regresa la cantidad como
    float.
    """
    texto = input(mensaje)
    while not es_numero(texto) or not validar_cantidad(float(texto)):
        print("Escribe una cantidad mayor a cero, por ejemplo 150 o 99.5.")
        texto = input(mensaje)
    return float(texto)


def validar_categoria(categoria):
    """Limpia la categoría y revisa que sea una de las del programa.

    Quita espacios y pasa el texto a minúsculas. Regresa la categoría
    si está en la lista del programa; si no, avisa al usuario y
    regresa "otros".
    """
    categoria = categoria.strip().lower()

    if categoria == "comida":
        return categoria
    elif categoria == "transporte":
        return categoria
    elif categoria == "escuela":
        return categoria
    elif categoria == "salud":
        return categoria
    elif categoria == "entretenimiento":
        return categoria
    elif categoria == "vivienda":
        return categoria
    elif categoria == "gustos":
        return categoria
    else:
        print("Esa categoría no está en la lista, se guardará como otros.")
        return "otros"


def mostrar_mensaje_dinero(dinero_disponible):
    """Muestra un mensaje según el dinero disponible que recibe.

    Avisa si el dinero es negativo, si es cero o si aún queda dinero.
    """
    if dinero_disponible < 0:
        print("Cuidado: gastaste más dinero del que recibiste.")
    elif dinero_disponible == 0:
        print("Ya no te queda dinero disponible.")
    else:
        print("¡Muy bien!, aún tienes dinero disponible.")


def mostrar_menu():
    """Muestra las opciones del menú principal."""
    print("******* Menú *******")
    print("1. Registrar ingreso")
    print("2. Registrar gasto")
    print("3. Ver historial de movimientos")
    print("4. Buscar gastos por categoría")
    print("5. Salir")
    print()


def validar_texto(texto):
    """Limpia un texto capturado por el usuario.

    Quita espacios al inicio y al final y las comas (porque separan los
    datos en el archivo de movimientos) y lo pasa a minúsculas. Si el
    texto queda vacío, regresa "sin especificar".
    """
    texto = texto.replace(",", "").strip()
    if texto == "":
        return "sin especificar"
    else:
        return texto.lower()


def formatear_dinero(cantidad):
    """Regresa la cantidad como texto con signo de pesos.

    Redondea a dos decimales con round, por lo que algunas cantidades
    se muestran con un solo decimal (por ejemplo, $50.0).
    """
    return "$" + str(round(cantidad, 2))


def buscar_gastos():
    """Busca y muestra los gastos de una categoría.

    Pide al usuario el texto a buscar y muestra los gastos cuya
    categoría lo contiene, cuántos se encontraron y el total gastado.
    """
    busqueda = input("Categoría que quieres buscar: ").strip().lower()

    if busqueda == "":
        print("No escribiste nada para buscar.")
        print()
    else:
        encontrados = 0
        total = 0
        for i in range(len(matriz[1])):
            if busqueda in matriz[1][i]:
                print(matriz[1][i].capitalize(), ": ",
                      formatear_dinero(matriz[0][i]))
                encontrados += 1
                total += matriz[0][i]

        if encontrados == 0:
            print("No se encontraron gastos con esa categoría.")
        else:
            print("Gastos encontrados: ", encontrados)
            print("Total gastado: ", formatear_dinero(total))
        print()


def guardar_datos():
    """Guarda el historial de ingresos y gastos en archivos CSV.

    Convierte las listas en DataFrames de pandas y los escribe en
    historialGastos.csv e historialIngresos.csv.
    """
    diccionario_gastos = {
        "Gastos": matriz[0],
        "Categoría Gastos": matriz[1]
    }
    df_gastos = pd.DataFrame(diccionario_gastos)

    diccionario_ingresos = {
            "Ingresos": lista_ingresos,
        }
    df_ingresos = pd.DataFrame(diccionario_ingresos)

    df_gastos.to_csv("historialGastos.csv", index=False)
    df_ingresos.to_csv("historialIngresos.csv", index=False)


def cargar_datos():
    """Carga el historial guardado en los archivos CSV.

    Si existen historialGastos.csv e historialIngresos.csv, los lee con
    pandas y actualiza lista_ingresos, la matriz de gastos y
    dinero_total. Si no existen, avisa que no hay registros anteriores.
    """
    global lista_ingresos
    global dinero_total

    if (verificar_existencia("historialGastos.csv")
            and verificar_existencia("historialIngresos.csv")):
        df_gastos = pd.read_csv("historialGastos.csv", sep=",")
        df_ingresos = pd.read_csv("historialIngresos.csv", sep=",")

        lista_ingresos = df_ingresos["Ingresos"].to_list()
        matriz[1] = df_gastos["Categoría Gastos"].to_list()
        matriz[0] = df_gastos["Gastos"].to_list()

        dinero_total = calcular_dinero_disponible(sum(lista_ingresos),
                                                  sum(matriz[0]))
    else:
        print("No se encontraron registros anteriores")
        print()


def guardar_movimiento(tipo, cantidad, descripcion):
    """Agrega un movimiento al final del archivo de movimientos.

    Recibe el tipo ("ingreso" o "gasto"), la cantidad y la descripción,
    y los escribe en una línea con el formato tipo,cantidad,descripcion.
    """
    archivo = open(RUTA_MOVIMIENTOS, "at", encoding="utf-8")
    archivo.write(f"{tipo},{cantidad},{descripcion}\n")
    archivo.close()


def mostrar_movimientos_guardados():
    """Lee y muestra los movimientos guardados en el archivo.

    Recorre el archivo línea por línea y muestra cada movimiento. Si no
    hay ninguno, avisa que todavía no hay movimientos guardados.
    """
    archivo = abrir_archivo(RUTA_MOVIMIENTOS)
    contador = 0

    print("Movimientos guardados en el archivo:")
    for linea in archivo:
        # Borrar salto de línea del final y espacios en blanco
        linea = linea.strip("\n").strip()
        if linea != "":
            datos = linea.split(",")
            tipo = datos[0]
            cantidad = float(datos[1])
            descripcion = datos[2]
            print(tipo.capitalize(), ": ", formatear_dinero(cantidad),
                  "(", descripcion, ")")
            contador += 1

    if contador == 0:
        print("Todavía no hay movimientos guardados.")
    print()

    archivo.close()


def categoria_mayor_gasto():
    """Regresa la categoría en la que se gastó más dinero.

    Suma los gastos de cada categoría y regresa la de mayor total. Si
    no hay gastos, regresa "ninguna".
    """
    categorias = ["comida", "transporte", "escuela", "salud",
                  "entretenimiento", "vivienda", "gustos", "otros"]
    mayor_categoria = "ninguna"
    mayor_total = 0

    for categoria in categorias:
        total = 0
        for i in range(len(matriz[1])):
            if matriz[1][i] == categoria:
                total += matriz[0][i]

        if total > mayor_total:
            mayor_total = total
            mayor_categoria = categoria

    return mayor_categoria


def guardar_resumen():
    """Guarda un resumen de las finanzas en el archivo de resumen.

    Escribe el total de ingresos, el total de gastos, el dinero
    disponible y la categoría con más gasto. Reemplaza el resumen
    anterior.
    """
    total_ingresos = sum(lista_ingresos)
    total_gastos = sum(matriz[0])
    dinero_disponible = calcular_dinero_disponible(total_ingresos,
                                                   total_gastos)

    archivo = open(RUTA_RESUMEN, "wt", encoding="utf-8")
    archivo.write(f"Total de ingresos: {formatear_dinero(total_ingresos)}\n")
    archivo.write(f"Total de gastos: {formatear_dinero(total_gastos)}\n")
    archivo.write("Dinero disponible: "
                  f"{formatear_dinero(dinero_disponible)}\n")
    archivo.write(f"Categoría con más gasto: {categoria_mayor_gasto()}\n")
    archivo.close()

    print("Se guardó el resumen en", RUTA_RESUMEN)


def mostrar_resumen_anterior():
    """Muestra el resumen guardado la última vez que se usó el programa.

    Si el archivo de resumen está vacío, avisa que todavía no hay uno.
    """
    archivo = abrir_archivo(RUTA_RESUMEN)
    contenido = archivo.read()
    archivo.close()

    if contenido == "":
        print("Todavía no hay un resumen guardado.")
    else:
        print("******* Resumen de la última vez *******")
        print(contenido)


# *******************************************************************
# Inicio
print("Bienvenido a Pluto, tu herramienta de organización de finanzas "
      "personales")
# *******************************************************************

# Variable para que el programa se repita
inicio = True

cargar_datos()

mostrar_resumen_anterior()

while inicio:
    mostrar_menu()
    opcion = input("Elige una opción: ").strip()

    print()

    if opcion == "1":
        print("******* Ingreso *******")
        ingreso, origen = registrar_ingreso()
        mostrar_movimiento(ingreso, origen)

    elif opcion == "2":
        print("******* Gasto *******")
        gasto, categoria = registrar_gasto()
        mostrar_movimiento(gasto, categoria)

    elif opcion == "3":
        print("******* Historial de movimientos *******")
        mostrar_historial()

    elif opcion == "4":
        print("******* Buscar gastos *******")
        buscar_gastos()

    elif opcion == "5":
        print("Saliendo del programa...")
        guardar_datos()
        guardar_resumen()
        inicio = False
    else:
        print("Opción no válida.")

# *******************************************************************
print("Gracias por cuidar tus finanzas personales :D")
# *******************************************************************
