"""El informe de la semana, tal como lo deja la lección de Git.

Es el fichero sobre el que se practica en el panel de control de código de VS
Code: cambiar una columna, ver la diferencia, descartar el cambio y confirmar una
versión con un mensaje que se entiende.

    uv run python informe.py
"""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"  # la carpeta datos del repositorio

ventas = pd.read_csv(DATOS / "ventas_semana.csv")
total = ventas["importe"].sum()
print(f"Total de la semana: {total:.2f} euros")
