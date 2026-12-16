"""Práctica 1: la semana, con listas y bucles.

La semana del 2 al 8 de junio deja 141 ventas. Con listas y bucles, sin pandas
más allá de la lectura del fichero, quieres tres cosas: cuánto se vendió por
canal, cuánto cada día y cuál fue el mejor y el peor día.

La lectura del fichero ya está hecha y devuelve una lista de diccionarios, una
fila por venta. Rellena el resto con `for`, `sum`, `len` y los diccionarios que
ya has visto.

Ejecuta:

    uv run python 03-colecciones-y-bucles/practicas/practica_1.py

La solución está en soluciones/practica_1_resuelta.py.
"""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"


def leer_ventas() -> list[dict]:
    """Devuelve las ventas de la semana, una fila del fichero por diccionario."""
    return pd.read_csv(DATOS / "ventas_semana.csv").to_dict("records")


def importes_de(ventas: list[dict], canal: str) -> list[float]:
    """Con una comprensión: el importe de cada venta hecha por `canal`."""
    raise NotImplementedError


def media(importes: list[float]) -> float:
    """La media de una lista de importes, redondeada a dos decimales."""
    raise NotImplementedError


def total_por_dia(ventas: list[dict]) -> dict:
    """Con un bucle y `get()`: el importe vendido cada día.

    La clave es la fecha, tal como viene del fichero, y el valor, el importe
    sumado de sus filas, redondeado a dos decimales.
    """
    raise NotImplementedError


def mejor_dia(por_dia: dict) -> str:
    """Con un bucle: la fecha del día que más facturó."""
    raise NotImplementedError


def peor_dia(por_dia: dict) -> str:
    """Con un bucle: la fecha del día que menos facturó."""
    raise NotImplementedError


if __name__ == "__main__":
    ventas = leer_ventas()
    assert len(ventas) == 141, "Deberían ser 141 filas"

    app = importes_de(ventas, "App")
    assert len(app) == 25, f"La app tiene 25 filas, no {len(app)}"
    assert round(sum(app), 2) == 1608.58, "El total de la app no cuadra"
    assert media(app) == 64.34, "Revisa la división"

    tienda = importes_de(ventas, "Tienda")
    assert len(tienda) == 6, "En la tienda hubo 6 ventas, en 5 pedidos"
    assert media(tienda) == 55.68, "La media de la tienda"

    web = importes_de(ventas, "Web")
    assert len(web) == 110 and media(web) == 61.58, "La web es el canal grande"

    por_dia = total_por_dia(ventas)
    assert len(por_dia) == 7, f"Hay 7 días, no {len(por_dia)}"
    assert round(sum(por_dia.values()), 2) == 8716.56, "Los días no suman el total"
    assert por_dia["2025-06-05"] == 1572.51, "El jueves de la semana"

    assert mejor_dia(por_dia) == "2025-06-08", "El 8 de junio fue el mejor día"
    assert peor_dia(por_dia) == "2025-06-06", "El 6 de junio fue el peor"

    print("Práctica superada: la semana está por canal y por día")
