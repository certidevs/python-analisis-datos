"""Solución de la práctica 2: los productos que más se venden.

Ejecuta las mismas comprobaciones que practica_2.py, con las funciones hechas.

    uv run python 01-tu-primer-analisis/practicas/soluciones/practica_2_resuelta.py
"""

import sys
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

# La práctica y la solución comparten la lectura del fichero y su carpeta.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from practica_2 import (  # noqa: E402
    DATOS,
    GRAFICO,
    SALIDA,
    nombre_de,
)


def facturacion_por_producto(semana: pd.DataFrame) -> pd.DataFrame:
    tabla = semana.groupby("producto").agg(unidades=("unidades", "sum"), importe=("importe", "sum"))
    tabla["importe"] = tabla["importe"].round(2)
    return tabla


def ordenar_por_importe(tabla: pd.DataFrame) -> pd.DataFrame:
    return tabla.sort_values("importe", ascending=False)


def ordenar_por_unidades(tabla: pd.DataFrame) -> pd.DataFrame:
    return tabla.sort_values("unidades", ascending=False)


def top(tabla: pd.DataFrame, n: int) -> pd.DataFrame:
    return tabla.head(n)


def productos_distintos(semana: pd.DataFrame) -> int:
    return semana["producto"].nunique()


def dibujar(ranking: pd.DataFrame, ruta: Path) -> None:
    ranking["importe"].sort_values().plot.barh(figsize=(8, 2.6), ylabel="")
    plt.title("Importe vendido por producto, del 2 al 8 de junio")
    plt.tight_layout()
    plt.savefig(ruta, bbox_inches="tight")
    plt.close()


if __name__ == "__main__":
    semana = pd.read_csv(DATOS / "ventas_semana.csv")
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
