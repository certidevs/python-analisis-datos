"""Solución de la práctica 2: la función corregida.

Ejecuta las mismas comprobaciones que practica_2.py, con las funciones hechas.

    uv run python 06-informe-reproducible/practicas/soluciones/practica_2_resuelta.py
"""

import sys
from pathlib import Path

import pandas as pd

# La práctica y la solución comparten la lectura del fichero y su carpeta.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from practica_2 import leer_semana  # noqa: E402


def importe_medio_por_producto(ventas: pd.DataFrame) -> float:
    if ventas.empty:
        return 0.0
    por_producto = ventas.groupby("producto")["importe"].sum()
    return round(por_producto.mean(), 2)


def peso_categoria(ventas: pd.DataFrame, categoria: str) -> float:
    if ventas.empty:
        return 0.0
    total = ventas["importe"].sum()
    if total == 0:
        return 0.0
    de_la_categoria = ventas[ventas["categoria"] == categoria]["importe"].sum()
    return round(de_la_categoria / total * 100, 2)


def mejor_categoria(ventas: pd.DataFrame) -> str:
    por_categoria = ventas.groupby("categoria")["importe"].sum()
    return str(por_categoria.idxmax())


if __name__ == "__main__":
    semana = leer_semana()

    ejemplo = pd.DataFrame({"producto": ["A", "A", "B"], "importe": [10.0, 20.0, 30.0]})
    assert importe_medio_por_producto(ejemplo) == 30.0, "A suma 30 y B suma 30"

    otro = pd.DataFrame({"producto": ["A", "B", "B"], "importe": [100.0, 5.0, 5.0]})
    assert importe_medio_por_producto(otro) == 55.0, "A suma 100 y B suma 10"
    assert round(otro["importe"].mean(), 2) == 36.67, "Y la media de las filas no es eso"

    sin_filas = semana[semana["importe"] < 0]
    assert len(sin_filas) == 0, "No hay ventas negativas"
    assert importe_medio_por_producto(sin_filas) == 0.0, "Sin filas, cero y no un error"
    assert importe_medio_por_producto(semana.head(0)) == 0.0, "Lo mismo con la tabla vacía"

    assert importe_medio_por_producto(semana) == 272.39, "La media de los 32 productos"
    assert round(semana["importe"].mean(), 2) == 61.82, "La media de las 141 filas"

    assert peso_categoria(semana, "Ropa") == 15.35, "El peso de Ropa en la semana"
    assert peso_categoria(semana, "Electrónica") == 6.99, "El de Electrónica"
    assert peso_categoria(semana, "Deportes") == 0.0, "Esa categoría no existe"
    assert peso_categoria(sin_filas, "Ropa") == 0.0, "Y sin filas tampoco"

    assert mejor_categoria(semana) == "Acampada", "La que más facturó esa semana"

    print("Práctica superada: la función corregida pasa las cuatro pruebas")
