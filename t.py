import sys
from pathlib import Path
import pandas as pd

# Busca hacia arriba la carpeta raíz que contiene 'src'
raiz = next(p for p in [Path.cwd(), *Path.cwd().parents] if (p / "src").exists())
sys.path.insert(0, str(raiz))

import src.preprocesamiento as pp  # Importa el módulo de preprocesamiento.
import src.emisiones_madrid as em


# Pruebas funcionales

# Inicialización predeterminada
# print(preprocesar_datos())
# Resultado esperado: 218.039 filas y 7 columnas.
# Output: [218039 rows x 7 columns]

# Carpeta personalizada
# print(preprocesar_datos(ruta='D:\CursoMusk\Machine learning\RECURSOS FINAL MODULO 1\data'))
# Resultado esperado: Mismo resultado si contiene los mismos cuatro CSV.
# Output: Mismo resultado [218039 rows x 7 columns]

# Lista explícita
# print(preprocesar_datos(
#     archivos=[
#         'D:/CursoMusk/Machine learning/RECURSOS FINAL MODULO 1/data/emisiones-2016.csv', 
#         'D:/CursoMusk/Machine learning/RECURSOS FINAL MODULO 1/data/emisiones-2018.csv'
#         ]))
# Resultado esperado: Procesar únicamente los archivos seleccionados.
# Output: 
# 2 de 2 archivos habilitados para la evaluación: emisiones-2016.csv, emisiones-2018.csv
# [108759 rows x 7 columns]

# Argumentos incompatibles
# print(preprocesar_datos(
#     archivos=
#     ['D:/CursoMusk/Machine learning/RECURSOS FINAL MODULO 1/data/emisiones-2016.csv'], 
#     ruta=
#     'D:/CursoMusk/Machine learning/RECURSOS FINAL MODULO 1/data'
#     ))
# Resultado esperado: ValueError.
# Output: ValueError: Indica 'archivos' o 'ruta', pero no ambos a la vez.

# Lista vacía
# print(preprocesar_datos(archivos=[]))
# Resultado esperado: ValueError.
# Output: ValueError: La lista de archivos proporcionada está vacía.

# Carpeta inexistente
# print(preprocesar_datos(
#     ruta=
#     'D:/CursoMusk/Machine learning/RECURSOS FINAL MODULO 1/datos'
#     ))
# Resultado esperado: FileNotFoundError.
# Output: FileNotFoundError: No se encontró la carpeta: 'datos'

# CSV con esquema incorrecto
# print(preprocesar_datos(
#     archivos=
#     ['D:\CursoMusk\Machine learning\RECURSOS FINAL MODULO 1\emisiones_16_19.csv']
#     ))
# Resultado esperado: Rechazar el archivo incompatible.
# Output: 
# 1 archivos rechazados: ['emisiones_16_19.csv']
# ValueError: Ningún archivo cumplió con las columnas requeridas.