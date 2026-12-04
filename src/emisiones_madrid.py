import sys
from pathlib import Path
import pandas as pd

# Busca hacia arriba la carpeta raíz que contiene 'src'
raiz = next(p for p in [Path.cwd(), *Path.cwd().parents] if (p / "src").exists())
sys.path.insert(0, str(raiz))

import src.preprocesamiento as pp  # Importa el módulo de preprocesamiento.


class EmisionesMadrid:
    
    def __init__(self, csv_files=None):

        self.dataframe: pd.DataFrame = pp.preprocesar_datos()
        self.estaciones: list = self._obtener_valores_unicos("ESTACION")
        self.contaminantes: list = self._obtener_valores_unicos("MAGNITUD")

    def obtener_valores_unicos(self, nombre: str) -> list:
        assert nombre in self.dataframe.columns, (
            f"La columna '{nombre}' no existe en el DataFrame."
        )
        return sorted(self.dataframe[nombre].dropna().unique().tolist())