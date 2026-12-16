"""Solución de la práctica 1: los indicadores de los dos años.

Ejecuta las mismas comprobaciones que practica_1.py, con las funciones hechas.

    uv run python 06-informe-reproducible/practicas/soluciones/practica_1_resuelta.py
"""

import sys
from pathlib import Path

import pandas as pd

# La práctica y la solución comparten la lectura del fichero y su carpeta.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from practica_1 import SALIDA, guardar, leer_ventas  # noqa: E402


def importe_por_categoria(ventas: pd.DataFrame) -> pd.Series:
    return ventas.groupby("categoria")["importe"].sum().round(2).sort_values(ascending=False)


def peso_por_categoria(ventas: pd.DataFrame) -> pd.Series:
    total = ventas["importe"].sum()
    return (ventas.groupby("categoria")["importe"].sum() / total * 100).round(2)


def importe_app(ventas: pd.DataFrame) -> float:
    app = ventas[ventas["canal"] == "App"]
    return round(app["importe"].sum(), 2)


def ventas_grandes(ventas: pd.DataFrame, umbral: float) -> int:
    return int((ventas["importe"] >= umbral).sum())


def importe_medio_por_pedido(ventas: pd.DataFrame) -> float:
    return round(ventas["importe"].sum() / ventas["pedido_id"].nunique(), 2)


def guardar(resumen: pd.DataFrame, ruta: Path) -> None:
    resumen.to_csv(ruta, index_label="categoria")


if __name__ == "__main__":
    ventas = leer_ventas()
    assert len(ventas) == 12638, f"Hay 12.638 ventas, no {len(ventas)}"
    total = ventas["importe"].sum()
    assert round(total, 2) == 866688.47, "El total de los dos años"

    por_categoria = importe_por_categoria(ventas)
    assert len(por_categoria) == 6, f"Hay 6 categorías, no {len(por_categoria)}"
    assert por_categoria.index[0] == "Ropa", "Ropa es la que más factura"
    assert por_categoria["Ropa"] == 241197.32, "Su importe"
    assert por_categoria["Calzado"] == 106890.22, "Y la que menos"
    assert round(por_categoria.sum(), 2) == 866688.47, "Los grupos suman el total"

    pesos = peso_por_categoria(ventas)
    assert pesos["Ropa"] == 27.83, "El peso de Ropa"
    assert pesos["Accesorios"] == 16.17, "El de Accesorios"
    assert round(pesos.sum(), 1) == 100.0, "Los porcentajes suman cien"

    assert importe_app(ventas) == 253859.6, "Lo vendido por la app"
    assert ventas_grandes(ventas, 200) == 641, "Las ventas de 200 euros o más"
    assert importe_medio_por_pedido(ventas) == 143.42, "Euros por pedido"

    guardar(por_categoria.rename("importe").to_frame(), SALIDA)
    assert SALIDA.exists(), "El fichero no se ha escrito"
    assert len(pd.read_csv(SALIDA)) == 6, "Una fila por categoría"

    print("Práctica superada: los indicadores de los dos años cuadran")
