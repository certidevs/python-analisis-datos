"""Práctica 2: los productos que más se venden.

La tienda tiene que decidir qué reponer antes del verano. Con las ventas de la
semana hay que sacar el ranking de productos por importe y ver cuál se vende en
más unidades, porque no es el mismo.

Usas pandas: `groupby` por producto, `sort_values` para ordenar, `head` para
quedarte con los primeros y `to_csv` para dejar la tabla escrita. El gráfico se
dibuja con matplotlib, como en la lección.

Rellena las funciones donde pone `raise NotImplementedError` y ejecuta:

    uv run python 01-tu-primer-analisis/practicas/practica_2.py

La solución está en soluciones/practica_2_resuelta.py.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"
SALIDA = Path(__file__).resolve().parent / "productos_top.csv"
GRAFICO = Path(__file__).resolve().parent / "productos_top.png"


def leer_semana() -> pd.DataFrame:
    """Lee las ventas de la semana. Este paso ya está hecho."""
    return pd.read_csv(DATOS / "ventas_semana.csv")


def facturacion_por_producto(semana: pd.DataFrame) -> pd.DataFrame:
    """Una fila por producto, con dos columnas: `unidades` e `importe`.

    `unidades` suma la columna `unidades` e `importe` suma la columna `importe`.
    El índice debe quedar con el nombre del producto.
    """
    raise NotImplementedError


def ordenar_por_importe(tabla: pd.DataFrame) -> pd.DataFrame:
    """La tabla ordenada por importe, del que más factura al que menos."""
    raise NotImplementedError


def ordenar_por_unidades(tabla: pd.DataFrame) -> pd.DataFrame:
    """La tabla ordenada por unidades vendidas, de mayor a menor."""
    raise NotImplementedError


def top(tabla: pd.DataFrame, n: int) -> pd.DataFrame:
    """Las primeras `n` filas de la tabla que le pasen."""
    raise NotImplementedError


def nombre_de(tabla: pd.DataFrame) -> str:
    """El nombre de la primera fila de la tabla. Este paso ya está hecho."""
    return str(tabla.index[0])


def productos_distintos(semana: pd.DataFrame) -> int:
    """Cuántos productos distintos hay en la semana."""
    raise NotImplementedError


def dibujar(ranking: pd.DataFrame, ruta: Path) -> None:
    """Guarda un gráfico de barras con el importe de cada producto.

    Ordena la columna `importe` y llámala con `.plot.barh()`. Después guarda la
    figura con `plt.savefig(ruta, bbox_inches="tight")`.
    """
    raise NotImplementedError


if __name__ == "__main__":
    semana = leer_semana()
    tabla = facturacion_por_producto(semana)

    assert len(tabla) == 32, f"Hay 32 productos distintos, no {len(tabla)}"
    assert productos_distintos(semana) == 32, "Da lo mismo que la tabla"
    assert round(tabla["importe"].sum(), 2) == 8716.56, "Los productos no suman el total"
    assert int(tabla["unidades"].sum()) == 185, "Faltan unidades por contar"

    ranking = ordenar_por_importe(tabla)
    assert nombre_de(ranking) == "Mochila Peñalara 20 L", "El cabeza de la tabla"
    assert ranking.loc["Mochila Peñalara 20 L", "importe"] == 886.52, "Revisa la suma"
    assert ranking.loc["Mochila Peñalara 20 L", "unidades"] == 15, "Ese producto son 15 unidades"

    cinco = top(ranking, 5)
    assert list(cinco.index) == [
        "Mochila Peñalara 20 L",
        "Saco Monte Perdido",
        "Tienda Cabrales 4P",
        "Chaqueta Posets",
        "Cantimplora térmica Ésera",
    ], "Mira el orden del ranking"

    unidades = ordenar_por_unidades(tabla)
    assert nombre_de(unidades) == "Mapa plegable Pirineos", "En unidades manda otro"
    assert unidades.loc["Mapa plegable Pirineos", "unidades"] == 20, "Son 20 unidades"

    cinco.to_csv(SALIDA, index_label="producto")
    dibujar(cinco, GRAFICO)
    assert GRAFICO.exists() and GRAFICO.stat().st_size > 0, "El gráfico no se ha guardado"

    print("Práctica superada: el ranking está en", SALIDA.name, "y el gráfico en", GRAFICO.name)
