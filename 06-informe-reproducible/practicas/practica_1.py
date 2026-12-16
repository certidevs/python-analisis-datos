"""Práctica 1: los indicadores de los dos años, con pandas.

`datos/ventas.csv` tiene 12.638 ventas de dos años. Con pandas quieres el cuadro
de mandos de la tienda: lo facturado por categoría y su peso sobre el total, lo
vendido por la app, cuántas ventas son grandes y cuánto gasta un pedido de media.

Después de cada cálculo conviene comprobarlo contra el total de la columna: si los
porcentajes no suman cien y los grupos no suman el total, algo se ha colado.

Ejecuta:

    uv run python 06-informe-reproducible/practicas/practica_1.py

La solución está en soluciones/practica_1_resuelta.py.
"""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"
SALIDA = Path(__file__).resolve().parent / "indicadores_categorias.csv"


def leer_ventas() -> pd.DataFrame:
    """Lee los dos años de ventas. Ya está hecho."""
    return pd.read_csv(DATOS / "ventas.csv")


def importe_por_categoria(ventas: pd.DataFrame) -> pd.Series:
    """Lo facturado por categoría, redondeado y del que más factura al que menos."""
    raise NotImplementedError


def peso_por_categoria(ventas: pd.DataFrame) -> pd.Series:
    """El porcentaje que aporta cada categoría al total, con dos decimales.

    Divide la serie de importes por categoría entre el total de la columna y
    multiplica por cien.
    """
    raise NotImplementedError


def importe_app(ventas: pd.DataFrame) -> float:
    """Lo facturado por la app, con una máscara: `ventas[ventas["canal"] == "App"]`."""
    raise NotImplementedError


def ventas_grandes(ventas: pd.DataFrame, umbral: float) -> int:
    """Cuántas ventas iguales o mayores que `umbral` hay en el fichero."""
    raise NotImplementedError


def importe_medio_por_pedido(ventas: pd.DataFrame) -> float:
    """Euros de media por pedido, redondeado a dos decimales.

    Un pedido puede tener varias filas, así que divide entre los `pedido_id`
    distintos, no entre el número de filas.
    """
    raise NotImplementedError


def guardar(resumen: pd.DataFrame, ruta: Path) -> None:
    """Escribe `resumen` en `ruta`, con el nombre de la categoría como columna."""
    raise NotImplementedError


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
