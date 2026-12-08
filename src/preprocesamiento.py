from pathlib import Path

import pandas as pd


# Listar archivos disponibles
def lista_archivos(ruta: str | Path | None = None) -> list[str]:
    if ruta is None: # Si no se proporciona una ruta, utiliza la carpeta data.
        ruta = Path(__file__).resolve().parent.parent / "data"
    else:
        # Comprueba que no sea un string vacío o solo espacios antes de convertir a Path
        if not str(ruta).strip():
            raise ValueError("La ruta proporcionada está vacía.")
        ruta = Path(ruta)

    print(ruta)
    if not ruta.is_dir():
        raise FileNotFoundError(f"No se encontró la carpeta: '{ruta.name}'")

    
    # Carga la lista de archivos
    archivos = [f.as_posix() for f in sorted((ruta).glob("*.csv"))]
    return archivos

# Gestiona la lista de archivos que cumplan con los requisitos para ser procesados
def validar_archivos(archivos: list[str]) -> list[str]:
    # Columnas mínimas para poder operar
    columnas_fijas = {
        "ESTACION",
        "MAGNITUD",
        "ANO",
        "MES",
    }  
    # Genera {'D01', 'D02', ..., 'D31'} debe tener al menos una en ese intervalo
    columnas_dias = {
        f"D{i:02d}" for i in range(1, 32)
    }  

    lista_csv = []
    csv_rechazados = []
    # Filtra los archivos y anuncia los que se descartan
    for f in archivos:
        columnas_csv = set(
            pd.read_csv(f, sep=";", nrows=0).columns.tolist()
        )  # Solo las columnas del archivo CSV
        
        # Obtiene las columnas 'D' que realmente están en este CSV (ej. {'D01', 'D02'})
        dias_presentes = columnas_dias & columnas_csv
        
        # Genera sus parejas 'V' esperadas (ej. {'V01', 'V02'})
        validaciones_esperadas = {f"V{d[1:]}" for d in dias_presentes}
        
        # Comprueba: columnas fijas + al menos una 'D' + todas sus parejas 'V' correspondientes
        if (
            columnas_fijas.issubset(columnas_csv)
            and bool(dias_presentes)
            and validaciones_esperadas.issubset(columnas_csv)
        ):
            lista_csv.append(f)
        else:
            csv_rechazados.append(Path(f).name)
            print(f"Descartado: {f}")  # Los archivos que no cumplen con los requisitos

    print(f"{len(csv_rechazados)} archivos rechazados: {csv_rechazados}")
    
    # Si la lista está vacía
    if not lista_csv:
        raise ValueError(
            "Ningún archivo cumplió con las columnas requeridas."
        )
        
    csv_aceptados = ", ".join(Path(f).name for f in lista_csv)
    print(
        f"{len(lista_csv)} de {len(archivos)} archivos habilitados para la evaluación: {csv_aceptados}"
    )
    return lista_csv


# DataFrame original unificado
def cargar_datos(archivos: list[str]) -> pd.DataFrame:
    df = pd.concat((pd.read_csv(f, sep=";") for f in archivos), ignore_index=True)
    return df


# DataFrame filtrado
def filtrar_columnas(df: pd.DataFrame) -> pd.DataFrame:
    df = df.filter(
        regex=r"^(ESTACION|MAGNITUD|ANO|MES)$|^D\d+|^V\d+"
    )  # Toma las cuatro especificadas más las que comienzan con 'D' y 'V' seguida de un número.
    return df


# DataFrame en formato largo
def reestructurar_datos(df: pd.DataFrame) -> pd.DataFrame:
    id_cols = ["ESTACION", "MAGNITUD", "ANO", "MES"]
    # Comprobar si existe al menos una fila duplicada según ["ESTACION", "MAGNITUD", "ANO", "MES"]
    hay_duplicados = df.duplicated(subset=id_cols).any()
    
    if hay_duplicados > 0:
        raise ValueError(
            f"Se encontraron {hay_duplicados} registros duplicados para {id_cols}."
    )
    
    # wide_to_long despivota 'D' y 'V' a la vez emparejándolos por el número de día (j)
    df = pd.wide_to_long(
        df,
        stubnames=["D", "V"], # Las letras base de los grupos de columnas que se quiere transformar en filas. Creará una columna llamada D (con las mediciones) y otra llamada V (con las validaciones).
        i=id_cols, # Las columnas fijas
        j="DIA", # • El nombre de la nueva columna donde se guardará la parte variable del nombre (el número 01, 02... 31 que acompañaba a la D y a la V).
        sep="", # Indica qué carácter separa el prefijo (D o V) del número (01)
        suffix=r"\d+", # Qué patrón buscar después del prefijo. \d+ 'uno o más dígitos' 
        ).reset_index().rename(columns={'D': 'VALOR','V': 'VALIDACION'}) # Resetea el índice y cambia los nombres de las columnas.
    return df


# DataFrame con fechas
def columna_fecha(df: pd.DataFrame) -> pd.DataFrame:
    df["FECHA"] = pd.to_datetime(
        dict(year=df["ANO"], month=df["MES"], day=df["DIA"]),
        errors="coerce",  # Coloca Nat en las filas de las fechas que no existen.
    )
    return df


# DataFrame depurado y ordenado
def limpiar_datos(df: pd.DataFrame) -> pd.DataFrame:
    # Determina cuántas mediciones válidas e inválidas existen antes de la limpieza.
    validos = (df["VALIDACION"] == 'V').sum()
    no_validos = (df["VALIDACION"] == 'N').sum()
    print(f'Hay {validos} válidos y {no_validos} no válidos antes de filtrar')
    
    df = df[df["VALIDACION"] == 'V'] # Filtra los valores no validos 'N'
    assert (df["VALIDACION"] == 'V').all(), "Quedaron registros no válidos en el DataFrame."
    
    df = df.drop(columns= 'VALIDACION') # Elimina la columna de 'VALIDACION' 
    df = df.dropna(subset=["FECHA"])  # Elimina las filas NaT de la columna 'FECHA'.
    return df.sort_values(by=["ESTACION", "FECHA"]).reset_index(
        drop=True
    )  # Ordena los datos por estaciones y fecha.


# DataFrame final Coordinación
def preprocesar_datos(
    archivos: list[str] | None = None,
    ruta: str | Path | None = None,
) -> pd.DataFrame:
    if archivos is not None and ruta is not None:
        raise ValueError("Indica 'archivos' o 'ruta', pero no ambos a la vez.")
    
    # Si no hay lista de archivos comienza con lista_archivos()
    if archivos is None:
        archivos = lista_archivos(ruta)
    elif not archivos:
        raise ValueError("La lista de archivos proporcionada está vacía.")

    
    archivos = validar_archivos(archivos)
    df = cargar_datos(archivos)
    df = filtrar_columnas(df)
    df = reestructurar_datos(df)
    df = columna_fecha(df)
    df = limpiar_datos(df)
    return df
