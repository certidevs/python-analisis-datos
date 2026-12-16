"""Práctica 1: la semana, día a día.

El lunes 9 de junio, la tienda quiere ver cómo se repartió la semana del 2 al 8:
cuánto se vendió cada día y cuántos pedidos hubo en cada uno. Tú vas a dejarle
la tabla escrita en un fichero.

Usa pandas como en la lección: `read_csv` para leer, `groupby` para agrupar,
`agg` para calcular varias columnas a la vez y `to_csv` para guardar. La receta
de leer el fichero ya está hecha; tú escribes el resto.

Rellena las funciones donde pone `raise NotImplementedError` y ejecuta:

    uv run python 01-tu-primer-analisis/practicas/practica_1.py

Cuando pasen las comprobaciones de abajo, la práctica está hecha. La solución
está en soluciones/practica_1_resuelta.py.
"""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"
SALIDA = Path(__file__).resolve().parent / "resumen_dias.csv"


def leer_semana() -> pd.DataFrame:
    """Lee las ventas de la semana. Este paso ya está hecho."""
    return pd.read_csv(DATOS / "ventas_semana.csv")


def resumen_por_dia(semana: pd.DataFrame) -> pd.DataFrame:
    """Una fila por día, con dos columnas: `pedidos` e `importe`.

    `pedidos` cuenta los `pedido_id` distintos de ese día (`nunique`) e
    `importe` suma la columna `importe`. El índice debe quedar con la fecha.
    """
    raise NotImplementedError


def ordenar(resumen: pd.DataFrame) -> pd.DataFrame:
    """La misma tabla, pero con el día que más vendió primero."""
    raise NotImplementedError


def primera_fila(tabla: pd.DataFrame) -> str:
    """El nombre de la primera fila de la tabla. Este paso ya está hecho."""
    return str(tabla.index[0])


def ultima_fila(tabla: pd.DataFrame) -> str:
    """El nombre de la última fila de la tabla. Este paso ya está hecho."""
    return str(tabla.index[-1])


def mejor_dia(resumen: pd.DataFrame) -> str:
    """La fecha del día que más facturé. Ordena la tabla y usa `primera_fila`."""
    raise NotImplementedError


def peor_dia(resumen: pd.DataFrame) -> str:
    """La fecha del día que menos facturó."""
    raise NotImplementedError


def importe_medio_por_pedido(resumen: pd.DataFrame) -> float:
    """Euros de media por pedido en toda la semana.

    Divide el total de `importe` entre el total de `pedidos` y redondea a dos
    decimales: un pedido puede aparecer en varios días distintos.
    """
    raise NotImplementedError


def guardar(resumen: pd.DataFrame, ruta: Path) -> None:
    """Escribe la tabla en `ruta`, sin la columna del índice."""
    raise NotImplementedError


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
