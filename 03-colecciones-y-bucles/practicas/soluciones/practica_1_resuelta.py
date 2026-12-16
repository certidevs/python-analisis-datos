"""Solución de la práctica 1: la semana, con listas y bucles.

Ejecuta las mismas comprobaciones que practica_1.py, con las funciones hechas.

    uv run python 03-colecciones-y-bucles/practicas/soluciones/practica_1_resuelta.py
"""

import sys
from pathlib import Path

# La práctica y la solución comparten la lectura del fichero y su carpeta.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from practica_1 import leer_ventas  # noqa: E402


def importes_de(ventas: list[dict], canal: str) -> list[float]:
    return [venta["importe"] for venta in ventas if venta["canal"] == canal]


def media(importes: list[float]) -> float:
    return round(sum(importes) / len(importes), 2)


def total_por_dia(ventas: list[dict]) -> dict:
    por_dia: dict = {}
    for venta in ventas:
        dia = venta["fecha"]
        por_dia[dia] = por_dia.get(dia, 0) + venta["importe"]
    return {dia: round(importe, 2) for dia, importe in por_dia.items()}


def mejor_dia(por_dia: dict) -> str:
    mejor, mayor = None, None
    for dia, importe in por_dia.items():
        if mayor is None or importe > mayor:
            mejor, mayor = dia, importe
    return str(mejor)


def peor_dia(por_dia: dict) -> str:
    peor, menor = None, None
    for dia, importe in por_dia.items():
        if menor is None or importe < menor:
            peor, menor = dia, importe
    return str(peor)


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
