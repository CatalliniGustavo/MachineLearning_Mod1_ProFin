import sys
from pathlib import Path
import pandas as pd
# Busca hacia arriba la carpeta raíz que contiene 'src'
raiz = next(p for p in [Path.cwd(), *Path.cwd().parents] if (p / "src").exists())
sys.path.insert(0, str(raiz))

import src.preprocesamiento as pp  # Importa el módulo de preprocesamiento.
#import src.emisiones_madrid as em
from src.emisiones_madrid import EmisionesMadrid

files = []
df = EmisionesMadrid()
print(df.emisiones_mensuales(1, 2016).shape)
# Output: (12, 2)
# print(df.emisiones_mensuales(2, 2016).shape)
# Output: ValueError: El contaminante "2" no existe
# print(df.emisiones_mensuales(1, 2020))
# Output: ValueError: El año "2020" no está incluido en los datos
# print(df.emisiones_mensuales(1, "abc"))
# Output: ValueError: El año 'abc' no es un número entero válido.
print(df.emisiones_mensuales(1, año=None))
# Output: ValueError: El año 'None' no es un número entero válido.
# serie = df.resumen_estacion(5, 1)
# print(serie)
# Output: ValueError: La estación 5 no se encuentra en la columna "ESTACION"
# serie = df.resumen_estacion(4, 2)
# print(serie)
# Output: ValueError: El contaminante 2 no se encuentra en la columna "MAGNITUD"
# Output: ValueError: La estación 5 no se encuentra en la columna "ESTACION"
# print(df.filtrar_datos(4, 1, ['2016-01-01', '2019-12-31']))
#Output: Name: VALOR, Length: 1456, dtype: float64
# print(df.filtrar_datos(4, 1, ['2015-01-01', '2019-12-31']))
#Output: Name: VALOR, Length: 1456, dtype: float64
# print(df.filtrar_datos(4, 1, ['2016-01-01', '2020-12-31']))
#Output: Name: VALOR, Length: 1456, dtype: float64
# print(df.filtrar_datos(4, 1, ['2017-01-01', '2018-12-31']))
#Output: 
# FECHA
# 2017-01-01     6.0
# 2018-12-31    18.0
# Name: VALOR, Length: 726, dtype: float64
# print(df.filtrar_datos(4, 1, ['2019-12-31', '2016-01-01']))
#Output: Name: VALOR, Length: 1456, dtype: float64
# print(df.filtrar_datos(4, 1, ['', '2019-12-31']))
#Output: ValueError: La fecha '' no puede estar vacía o ser nula.
# print(df.filtrar_datos(4, 1, ['01-01-2016','2019-12-31']))
#Output: Name: VALOR, Length: 1456, dtype: float64
# print(df.filtrar_datos(4, 1, ['2016','2018']))
#Output: 
# FECHA
# 2016-01-01    8.0
# 2018-01-01    1.0
# Name: VALOR, Length: 732, dtype: float64
# print(df.filtrar_datos(4, 1, ['2016-02-31', '2019-12-31']))
#Output: ValueError: La fecha 2016-02-31 no es válida
# print(df.filtrar_datos(4, 1, ['YYYY-02-31', '2019-12-31']))
#Output: ValueError: La fecha YYYY-02-31 no es válida
# print(df.filtrar_datos(5, 1, ['2016-01-01', '2019-12-31']))
# #Output: ValueError: La estación 5 no se encuentra en la columna "ESTACION"
# print(df.filtrar_datos(4, 2, ['2016-01-01', '2019-12-31']))
# #Output: ValueError: El contaminante 2 no se encuentra en la columna "MAGNITUD"
# print(df.filtrar_datos(4, 1, ['2019-12-31']))
# #Output: ValueError: Debe ingresar fecha de inicio y final
# print(df.filtrar_datos(4, 1, ['2020-01-01','2022-12-31']))
# #Output: Series([], Name: VALOR, dtype: float64)

# Inicialización automática.
# df = EmisionesMadrid()
# print(df.dataframe)
# Output:[218039 rows x 7 columns]

# Inicialización con una lista explícita de archivos.
# archivos=[
#     'D:/CursoMusk/Machine learning/RECURSOS FINAL MODULO 1/data/emisiones-2016.csv', 
#     'D:/CursoMusk/Machine learning/RECURSOS FINAL MODULO 1/data/emisiones-2018.csv'
#     ]
# df = EmisionesMadrid(archivos)
# print(df.dataframe)
# Verificar las dimensiones del DataFrame.
# Output: [108759 rows x 7 columns]

# Consultar las estaciones disponibles y su cantidad.
# df = EmisionesMadrid()
# print(f'Hay {len(df.estaciones)} estaciones disponibles: {df.estaciones}')
# Output: Hay 24 estaciones disponibles: [np.int64(4), np.int64(8), np.int64(11), 
# np.int64(16), np.int64(17), np.int64(18), np.int64(24), np.int64(27), 
# np.int64(35), np.int64(36), np.int64(38), np.int64(39), np.int64(40), 
# np.int64(47), np.int64(48), np.int64(49), np.int64(50), np.int64(54), 
# np.int64(55), np.int64(56), np.int64(57), np.int64(58), np.int64(59), 
# np.int64(60)]

# Consultar los contaminantes disponibles y su cantidad.
# df = EmisionesMadrid()
# print(f'Hay {len(df.contaminantes)} contaminantes disponibles: {df.contaminantes}')
# Output: Hay 14 disponibles: [np.int64(1), np.int64(6), np.int64(7), 
# np.int64(8), np.int64(9), np.int64(10), np.int64(12), np.int64(14), 
# np.int64(20), np.int64(30), np.int64(35), np.int64(42), np.int64(43), 
# np.int64(44)]

# Comprobar KeyError con una columna inexistente.
# df = EmisionesMadrid()
# print(df.obtener_valores_unicos('estaciones'))
# Output: KeyError: "La columna 'estaciones' no existe en el DataFrame."
# -------------------------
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
# 'D:/CursoMusk/Machine learning/RECURSOS FINAL MODULO 1/data/emisiones-2016.csv', 
# 'D:/CursoMusk/Machine learning/RECURSOS FINAL MODULO 1/data/emisiones-2018.csv'
# ]))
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