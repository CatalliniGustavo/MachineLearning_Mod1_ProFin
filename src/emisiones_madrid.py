import pandas as pd
from . import preprocesamiento as pp  # Importa el módulo de preprocesamiento.


class EmisionesMadrid:
    def __init__(self, csv_files: list[str] | None = None):

        self.dataframe: pd.DataFrame = pp.preprocesar_datos(csv_files)
        self.estaciones: list = self.obtener_valores_unicos("ESTACION")
        self.contaminantes: list = self.obtener_valores_unicos("MAGNITUD")

    def obtener_valores_unicos(self, nombre: str) -> list:
        if nombre not in self.dataframe.columns:
            raise KeyError(f"La columna '{nombre}' no existe en el DataFrame.")
        return sorted(self.dataframe[nombre].dropna().unique())

    # filtrar_datos(self, estacion, contaminante, rango_fechas): Filtra y
    # devuelve una serie con las emisiones de un contaminante en una
    # estación y rango de fechas específicos.
    def filtrar_datos(
        # Definir los tipos de los parámetros.
        self,
        estacion: int,
        contaminante: int,
        rango_fechas: list[str] | tuple[str | pd.Timestamp, str | pd.Timestamp],
    ) -> pd.Series:
        """Devuelve las mediciones de una estación y un contaminante
        dentro del intervalo de fechas indicado.
        Las fechas pueden proporcionarse en cualquier orden.
        Ambos extremos del intervalo están incluidos.
        Si no existen mediciones, devuelve una Series vacía.
        """
        # Validar la estación y el contaminante.
        if estacion not in self.estaciones:
            raise ValueError(
                f'La estación {estacion} no se encuentra en la columna "ESTACION"'
            )
        if contaminante not in self.contaminantes:
            raise ValueError(
                f'El contaminante {contaminante} no se encuentra en la columna "MAGNITUD"'
            )
        # Validar y convertir las dos fechas.
        if len(rango_fechas) != 2:
            raise ValueError("Debe ingresar fecha de inicio y final")
        fechas = []
        for f in rango_fechas:
            try:
                fecha_conv = pd.to_datetime(f)
            except ValueError as e:
                raise ValueError(f"La fecha {f} no es válida") from e
            if pd.isna(fecha_conv):
                raise ValueError(f"La fecha '{f}' no puede estar vacía o ser nula.")
            fechas.append(fecha_conv)
        # Ordenar cronológicamente las fechas para admitir
        # intervalos introducidos en cualquier orden.
        fechas.sort()
        fecha_inc = fechas[0]
        fecha_fin = fechas[1]
        # Combinar las condiciones de filtrado.
        condicion = (
            (self.dataframe["ESTACION"] == estacion)
            & (self.dataframe["MAGNITUD"] == contaminante)
            & (self.dataframe["FECHA"].between(fecha_inc, fecha_fin))
        )
        # Establecer FECHA como índice.
        serie = self.dataframe.loc[condicion].set_index("FECHA")["VALOR"].sort_index()
        # Retornar una Series con VALOR.
        return serie

    # o  resumen_estacion(self, estacion, contaminante): Proporciona un
    # resumen descriptivo de las emisiones de un contaminante en una
    # estación.
    def resumen_estacion(self, estacion: int, contaminante: int) -> pd.Series:
        serie = self.filtrar_datos(
            estacion,
            contaminante,
            [self.dataframe["FECHA"].min(), self.dataframe["FECHA"].max()],
        )
        return serie.describe()

    # emisiones_mensuales(self, contaminante, año): Devuelve un
    # DataFrame con el promedio mensual de emisiones de un contaminante
    # en un año dado.
    def emisiones_mensuales(self, contaminante: int, año: int | str) -> pd.DataFrame:
        if contaminante not in self.contaminantes:
            raise ValueError(f'El contaminante "{contaminante}" no existe')
        try:
            año = int(año)
        except (ValueError, TypeError) as e:
            raise ValueError(f"El año '{año}' no es un número entero válido.") from e
        if año not in self.obtener_valores_unicos("ANO"):
            raise ValueError(f'El año "{año}" no está incluido en los datos')
        df = self.dataframe[
            (self.dataframe["ANO"] == año)
            & (self.dataframe["MAGNITUD"] == contaminante)
        ]
        return df.groupby(["MES"])["VALOR"].mean().reset_index()

    # o  medias_mensuales_estacion(self, estacion): Devuelve el promedio
    # mensual de emisiones de todos los contaminantes en una estación
    # específica.
    def medias_mensuales_estacion(self, estacion: int) -> pd.DataFrame:
        if estacion not in self.estaciones:
            raise ValueError(f'La estación "{estacion}" no existe')
        df = self.dataframe[self.dataframe["ESTACION"] == estacion]
        return df.groupby(["MAGNITUD", "MES"])["VALOR"].mean().reset_index()

    # o  top_estacion_emisiones(self, contaminante, año): Muestra la estación
    # con mayor cantidad de emisiones de un contaminante en un año
    # específico.
    def top_estacion_emisiones(self, contaminante: int, año: int | str) -> pd.DataFrame:
        # Validar el contaminante.
        contaminante = self.validar_valor_entero(contaminante, "MAGNITUD")
        # Validar y convertir el año.
        año = self.validar_valor_entero(año, "ANO")
        # Filtrar las mediciones.
        df = self.dataframe[
            (self.dataframe["ANO"] == año)
            & (self.dataframe["MAGNITUD"] == contaminante)
        ]
        # Contemplar la ausencia de mediciones.
        if df.empty or df["VALOR"].dropna().empty:
            raise ValueError(
                f"No hay mediciones registradas para el contaminante {contaminante} en el año {año}."
            )
        # Agrupar por estación.
        # Calcular la suma acumulada.
        df = df.groupby("ESTACION", as_index=False)["VALOR"].sum(min_count=1).dropna()
        # Devolver todas las estaciones con el valor máximo.
        return df.loc[df["VALOR"] == df["VALOR"].max()]

    def validar_valor_entero(self, valor: int | str, columna: str) -> int:
        columna = columna.upper()
        try:
            valor = int(valor)
        except (ValueError, TypeError) as e:
            raise ValueError(f"'{valor}' no es un número entero válido.") from e
        if valor not in self.obtener_valores_unicos(columna):
            raise ValueError(f'El valor "{valor}" no existe en la columna {columna}')
        return valor
