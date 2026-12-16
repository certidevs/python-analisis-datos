"""Solución de la práctica 1: la semana, día a día.

Ejecuta las mismas comprobaciones que practica_1.py, con las funciones hechas.

    uv run python 01-tu-primer-analisis/practicas/soluciones/practica_1_resuelta.py
"""

import sys
from pathlib import Path

import pandas as pd

# La práctica y la solución comparten la lectura del fichero y su carpeta.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from practica_1 import (  # noqa: E402
    SALIDA,
    leer_semana,
    primera_fila,
    ultima_fila,
)


def resumen_por_dia(semana: pd.DataFrame) -> pd.DataFrame:
    resumen = semana.groupby("fecha").agg(
        pedidos=("pedido_id", "nunique"),
        importe=("importe", "sum"),
    )
    resumen["importe"] = resumen["importe"].round(2)
    return resumen


def ordenar(resumen: pd.DataFrame) -> pd.DataFrame:
    return resumen.sort_values("importe", ascending=False)


def mejor_dia(resumen: pd.DataFrame) -> str:
    return primera_fila(ordenar(resumen))


def peor_dia(resumen: pd.DataFrame) -> str:
    return ultima_fila(ordenar(resumen))


def importe_medio_por_pedido(resumen: pd.DataFrame) -> float:
    return round(resumen["importe"].sum() / resumen["pedidos"].sum(), 2)


def guardar(resumen: pd.DataFrame, ruta: Path) -> None:
    resumen.to_csv(ruta, index=False)


if __name__ == "__main__":
    semana = leer_semana()
    assert len(semana) == 141, "Deberían ser 141 filas de venta"

    resumen = resumen_por_dia(semana)
    assert len(resumen) == 7, f"Hay 7 días, no {len(resumen)}"
    assert round(resumen["importe"].sum(), 2) == 8716.56, "Los días no suman el total"

    assert mejor_dia(resumen) == "2025-06-08", "El 8 de junio fue el mejor día"
    assert peor_dia(resumen) == "2025-06-06", "El 6 de junio fue el peor día"
    assert resumen.loc["2025-06-08", "pedidos"] == 13, "Ese día hubo 13 pedidos"

    tabla = ordenar(resumen)
    assert list(tabla.index[:3]) == ["2025-06-08", "2025-06-05", "2025-06-02"], "Mira el orden"

    assert importe_medio_por_pedido(resumen) == 122.77, "Revisa la división"

    guardar(tabla, SALIDA)
    assert SALIDA.exists(), "El fichero no se ha escrito"
    assert len(pd.read_csv(SALIDA)) == 7, "El fichero debería tener 7 filas"

    print("Práctica superada: la semana está día a día y guardada en", SALIDA.name)
