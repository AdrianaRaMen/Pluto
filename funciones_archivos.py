"""Funciones de apoyo para manejar archivos en el Proyecto Pluto.

Permiten revisar si un archivo existe y abrirlo, creándolo vacío
cuando se quiere leer y todavía no existe.
"""

# pathlib: módulo de Python para trabajar con rutas de archivos.
# En Pluto se usa para revisar si un archivo existe antes de leerlo.
# Path crea un objeto con la ruta y Path.is_file regresa True si esa
# ruta es un archivo existente. Documentación:
# https://docs.python.org/3/library/pathlib.html#pathlib.Path.is_file

from pathlib import Path


def verificar_existencia(ruta):
    """Regresa True si la ruta corresponde a un archivo existente."""
    path = Path(ruta)
    return path.is_file()


# open: función integrada para abrir archivos. Se usa con
# encoding="utf-8" para que los acentos se lean igual en cualquier
# computadora. Documentación:
# https://docs.python.org/3/builtins/functions.html#open
def abrir_archivo(ruta, modo="r"):
    """Abre un archivo de texto en UTF-8 y lo regresa.

    Recibe la ruta y el modo ("r" leer, "w" escribir, "a" agregar). Si
    el modo es lectura y el archivo no existe, primero lo crea vacío
    para evitar un error.
    """
    if modo == "r":
        if not verificar_existencia(ruta):
            open(ruta, "x")

        return open(ruta, "r", encoding="utf-8")

    return open(ruta, modo, encoding="utf-8")
