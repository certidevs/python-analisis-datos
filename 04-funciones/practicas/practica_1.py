"""Práctica 1: el módulo de indicadores, con tipos y valores por defecto.

El módulo `indicadores.py` de la lección ya tiene `importe_venta` y `coste_envio`.
Aquí escribes el tuyo, con las mismas ideas: funciones con nombre, anotaciones de
tipo, un valor por defecto y una función que devuelve dos cosas en una tupla.

Las preguntas son de la semana del 2 al 8 de junio: cuánto factura cada canal,
cuánto pesa cada uno sobre el total y cuánto gasta un pedido de media.

La lectura del fichero ya está hecha. Rellena el resto y ejecuta:

    uv run python 04-funciones/practicas/practica_1.py

La solución está en soluciones/practica_1_resuelta.py.
"""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"


def leer_ventas() -> list[dict]:
    """Devuelve las ventas de la semana, una fila del fichero por diccionario."""
    return pd.read_csv(DATOS / "ventas_semana.csv").to_dict("records")


def importe_linea(unidades: int, precio: float, descuento: float = 0.0) -> float:
    """Importe de una línea de venta, con el descuento redondeado al final.

    El descuento es opcional: si no se pasa, la venta se cobra entera.
    """
    raise NotImplementedError


def resumen(ventas: list[dict], canal: str) -> tuple[float, int]:
    """Devuelve dos cosas en una tupla: el importe de ese canal y sus filas.

    El importe va redondeado a dos decimales.
    """
    raise NotImplementedError


def media(importes: list[float]) -> float:
    """La media de una lista de importes, redondeada a dos decimales."""
    raise NotImplementedError


def peso(parte: float, total: float) -> float:
    """Qué porcentaje representa una parte sobre un total, con dos decimales.

    No escribe el símbolo `%`: devuelve el número, para poder seguir operando.
    """
    raise NotImplementedError


def ticket_medio(ventas: list[dict]) -> float:
    """Euros de media por pedido en toda la semana.

    Un pedido puede tener varias filas, así que cuenta los `pedido_id` distintos
    con un conjunto, no las filas del fichero.
    """
    raise NotImplementedError


if __name__ == "__main__":
    ventas = leer_ventas()
    assert len(ventas) == 141, "Deberían ser 141 filas"

    # El valor por defecto y los argumentos por nombre
    assert importe_linea(2, 25.9) == 51.8, "Sin descuento se cobra entero"
    assert importe_linea(2, 25.9, 0.1) == 46.62, "Con el 10 %"
    assert importe_linea(1, 219.0, 0.3) == 153.3, "La chaqueta de plumas"
    assert importe_linea(unidades=2, precio=25.9, descuento=0.1) == 46.62, "Por nombre"

    importe_app, filas_app = resumen(ventas, "App")
    assert (importe_app, filas_app) == (1608.58, 25), "El canal de la app"
    importe_tienda, filas_tienda = resumen(ventas, "Tienda")
    assert (importe_tienda, filas_tienda) == (334.09, 6), "Seis ventas en cinco pedidos"

    importes = [venta["importe"] for venta in ventas]
    assert media(importes) == 61.82, "La media de una fila de venta"

    total = sum(importes)
    assert peso(1608.58, total) == 18.45, "El peso de la app"
    assert peso(334.09, total) == 3.83, "El de la tienda"
    assert peso(total, total) == 100.0, "Todo sobre todo"

    assert ticket_medio(ventas) == 122.77, "Euros por pedido, no por fila"

    print("Práctica superada: el módulo de indicadores funciona")
