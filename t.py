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

# # 1 Conversión del año
# # Magnitud 1, año '2016'.
# print(df.top_estacion_emisiones(1, '2016'))
# # Output: 
# #  ESTACION   VALOR
# # 1         8  4627.0

# # 2 Contaminante inexistente
# # Magnitud 2, año 2016.
# print(df.top_estacion_emisiones(2, 2016))
# # Output: ValueError: El valor "2" no existe en la columna MAGNITUD

# # 3 Año inexistente
# # Magnitud 1, año 2020.
# print(df.top_estacion_emisiones(1, 2020))
# # Output: ValueError: El valor "2020" no existe en la columna ANO

# # 4 Año no convertible
# # Magnitud 1, año 'abc'.
# print(df.top_estacion_emisiones(1, 'abc'))
# # Output: ValueError: 'abc' no es un número entero válido.

# # 5 Combinación sin mediciones
# # Contaminante y año válidos, pero sin registros asociados.
# # Instancia para no cargar los CSV reales
# em_test = object.__new__(EmisionesMadrid)
# # DataFrame ficticio sin mediciones con el contaminante 1 en 2017 y 8 en 2016
# em_test.dataframe = pd.DataFrame(
#     {
#         "ESTACION":[4, 4],
#         "MAGNITUD":[1,8],
#         "ANO":[2016, 2017],
#         "MES":[1,1],
#         "VALOR": [200, 200],
#     }
# )
# em_test.estaciones = em_test.obtener_valores_unicos("ESTACION")
# em_test.contaminantes = em_test.obtener_valores_unicos("MAGNITUD")
# print(em_test.top_estacion_emisiones(contaminante=1, año=2017))
# # Output: ValueError: No hay mediciones registradas para el contaminante 1 en el año 2017.

# # 6 Validación estadística
# # Comprobar independientemente la suma de la estación 8 y que ninguna otra la supera.
# suma_estacion_8 = df.dataframe.loc[
#     (df.dataframe["ANO"] == 2016)
#     & (df.dataframe["MAGNITUD"] == 1)
#     & (df.dataframe["ESTACION"] == 8),
#     "VALOR",
# ].sum()
# print(f"Suma estación 8: {suma_estacion_8}")

# for est in df.estaciones:
#     suma_estacion = df.dataframe.loc[
#         (df.dataframe["ANO"] == 2016)
#         & (df.dataframe["MAGNITUD"] == 1)
#         & (df.dataframe["ESTACION"] == est),
#         "VALOR",
#     ].sum()
#     print(f"Estación {est:>2}: {suma_estacion}")

#     if suma_estacion > suma_estacion_8:
#         print(
#             f"La estación {est} ({suma_estacion}) supera a la estación 8."
#         )
# # Output: 
# # Suma estación 8: 4627.0
# # Estación  4: 2742.0
# # Estación  8: 4627.0
# # Estación 11: 0.0
# # Estación 16: 0.0
# # Estación 17: 4119.0
# # Estación 18: 1796.0
# # Estación 24: 907.0
# # Estación 27: 0.0
# # Estación 35: 4017.0
# # Estación 36: 2617.0
# # Estación 38: 1364.0
# # Estación 39: 0.0
# # Estación 40: 2180.0
# # Estación 47: 0.0
# # Estación 48: 0.0
# # Estación 49: 0.0
# # Estación 50: 0.0
# # Estación 54: 0.0
# # Estación 55: 0.0
# # Estación 56: 0.0
# # Estación 57: 3243.0
# # Estación 58: 0.0
# # Estación 59: 0.0
# # Estación 60: 0.0

# # 7 Empate
# # Comprobar mediante datos ficticios que devuelve todas las estaciones empatadas.
# # Instancia para no cargar los CSV reales
# em_test = object.__new__(EmisionesMadrid)
# # DataFrame ficticio con un empate entre la estación 4 y la estación 8 (suma = 500)
# em_test.dataframe = pd.DataFrame(
#     {
#         "ESTACION":[4, 4, 8, 8, 5],
#         "MAGNITUD":[1,1,1,1,1],
#         "ANO":[2016, 2016, 2016, 2016, 2016],
#         "MES":[1,1,1,1,1],
#         "VALOR": [200.0, 300.0, 250.0, 250.0, 100.0],
#     }
# )
# em_test.estaciones = em_test.obtener_valores_unicos("ESTACION")
# em_test.contaminantes = em_test.obtener_valores_unicos("MAGNITUD")
# print(em_test.top_estacion_emisiones(contaminante=1, año=2016))
# # Output: 
# # ESTACION  VALOR
# # 0         4  500.0
# # 2         8  500.0

# # Estación 5
# print(df.medias_mensuales_estacion(5))
# # Output: ValueError: La estación "5" no existe
# # Debe generar ValueError.

# # Estación 60
# print((df.medias_mensuales_estacion(60))['MAGNITUD'].unique())
# print(df.medias_mensuales_estacion(60))
# # Output: [ 7  8 10 12 14]
# # MAGNITUD  MES       VALOR
# # 0          7    1   30.032258
# # 1          7    2   17.300885
# # 2          7    3    8.580645
# # 3          7    4    4.591667
# # 4          7    5    3.717742
# # 5          7    6    3.058824
# # 6          7    7    2.419355
# # 7          7    8    2.169355
# # 8          7    9    4.750000
# # 9          7   10   12.330645
# # 10         7   11   23.508333
# # 11         7   12   35.459677
# # 12         8    1   45.911290
# # 13         8    2   39.194690
# # 14         8    3   29.870968
# # 15         8    4   25.175000
# # 16         8    5   21.975806
# # 17         8    6   21.840336
# # 18         8    7   22.564516
# # 19         8    8   19.806452
# # 20         8    9   29.308333
# # 21         8   10   33.975806
# # 22         8   11   37.100000
# # 23         8   12   47.048387
# # 24        10    1   12.612903
# # 25        10    2   18.230088
# # 26        10    3   12.911290
# # 27        10    4   15.400000
# # 28        10    5   14.772358
# # 29        10    6   22.858333
# # 30        10    7   25.300813
# # 31        10    8   24.177419
# # 32        10    9   16.361345
# # 33        10   10   16.572581
# # 34        10   11   12.066667
# # 35        10   12   13.112903
# # 36        12    1   91.943548
# # 37        12    2   65.725664
# # 38        12    3   43.064516
# # 39        12    4   32.208333
# # 40        12    5   27.685484
# # 41        12    6   26.521008
# # 42        12    7   26.290323
# # 43        12    8   23.096774
# # 44        12    9   36.575000
# # 45        12   10   52.854839
# # 46        12   11   73.175000
# # 47        12   12  101.411290
# # 48        14    1   35.733871
# # 49        14    2   46.168142
# # 50        14    3   64.373984
# # 51        14    4   73.958333
# # 52        14    5   77.048780
# # 53        14    6   80.466667
# # 54        14    7   88.822581
# # 55        14    8   85.830645
# # 56        14    9   69.216667
# # 57        14   10   44.370968
# # 58        14   11   35.837607
# # 59        14   12   26.024590
# # Debe devolver únicamente los contaminantes medidos en esa estación.

# # Validación estadística
# print(df.dataframe.loc[
#     (df.dataframe["ESTACION"] == 4)
#     & (df.dataframe["MAGNITUD"] == 1)
#     & (df.dataframe["MES"] == 1),
#     "VALOR",].mean()
#       )
# # Output: 8.943548387096774
# # Comprobar manualmente la media de la magnitud 1 en enero para la estación 4.

# print(df.medias_mensuales_estacion(4))
# # Output: 
# # MAGNITUD  MES       VALOR
# # 0          1    1    8.943548
# # 1          1    2    8.663717
# # 2          1    3    7.629032
# # 3          1    4    4.350000
# # 4          1    5    4.016129
# # 5          1    6    4.092437
# # 6          1    7    5.629032
# # 7          1    8    7.104839
# # 8          1    9    7.891667
# # 9          1   10    8.098361
# # 10         1   11    7.491525
# # 11         1   12    8.346774
# # 12         6    1    0.537398
# # 13         6    2    0.471681
# # 14         6    3    0.389516
# # 15         6    4    0.379167
# # 16         6    5    0.335484
# # 17         6    6    0.310924
# # 18         6    7    0.295968
# # 19         6    8    0.306452
# # 20         6    9    0.384167
# # 21         6   10    0.475207
# # 22         6   11    0.479661
# # 23         6   12    0.574194
# # 24         7    1   61.540323
# # 25         7    2   42.893805
# # 26         7    3   22.911290
# # 27         7    4   16.616667
# # 28         7    5   12.975806
# # 29         7    6   13.277311
# # 30         7    7   11.435484
# # 31         7    8    9.645161
# # 32         7    9   24.683333
# # 33         7   10   47.233871
# # 34         7   11   49.413793
# # 35         7   12   72.298387
# # 36         8    1   52.032258
# # 37         8    2   49.495575
# # 38         8    3   40.411290
# # 39         8    4   37.891667
# # 40         8    5   36.774194
# # 41         8    6   39.613445
# # 42         8    7   39.685484
# # 43         8    8   37.145161
# # 44         8    9   49.666667
# # 45         8   10   51.314516
# # 46         8   11   47.275862
# # 47         8   12   52.838710
# # 48        12    1  146.354839
# # 49        12    2  115.247788
# # 50        12    3   75.540323
# # 51        12    4   63.291667
# # 52        12    5   56.556452
# # 53        12    6   59.899160
# # 54        12    7   57.282258
# # 55        12    8   52.008065
# # 56        12    9   87.491667
# # 57        12   10  123.717742
# # 58        12   11  122.965517
# # 59        12   12  163.620968
# print(df.emisiones_mensuales(1, 2016).shape)
# # Output: (12, 2)
# print(df.emisiones_mensuales(2, 2016))
# # Output: ValueError: El contaminante "2" no existe
# print(df.emisiones_mensuales(1, 2020))
# # Output: ValueError: El año "2020" no está incluido en los datos
# print(df.emisiones_mensuales(1, "abc"))
# # Output: ValueError: El año 'abc' no es un número entero válido.
# print(df.emisiones_mensuales(1, año=None))
# # Output: ValueError: El año 'None' no es un número entero válido.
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