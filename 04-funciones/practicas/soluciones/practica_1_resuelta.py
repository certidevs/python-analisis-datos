"""Solución de la práctica 1: el módulo de indicadores.

Ejecuta las mismas comprobaciones que practica_1.py, con las funciones hechas.

    uv run python 04-funciones/practicas/soluciones/practica_1_resuelta.py
"""

import sys
from pathlib import Path

# La práctica y la solución comparten la lectura del fichero y su carpeta.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from practica_1 import leer_ventas  # noqa: E402


def importe_linea(unidades: int, precio: float, descuento: float = 0.0) -> float:
    return round(unidades * precio * (1 - descuento), 2)


def resumen(ventas: list[dict], canal: str) -> tuple[float, int]:
    filas = [venta for venta in ventas if venta["canal"] == canal]
    importe = round(sum(venta["importe"] for venta in filas), 2)
    return importe, len(filas)


def media(importes: list[float]) -> float:
    return round(sum(importes) / len(importes), 2)


def peso(parte: float, total: float) -> float:
    return round(parte / total * 100, 2)


def ticket_medio(ventas: list[dict]) -> float:
    total = sum(venta["importe"] for venta in ventas)
    pedidos = len({venta["pedido_id"] for venta in ventas})
    return round(total / pedidos, 2)


if __name__ == "__main__":
    ventas = leer_ventas()
    assert len(ventas) == 141, "Deberían ser 141 filas"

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
