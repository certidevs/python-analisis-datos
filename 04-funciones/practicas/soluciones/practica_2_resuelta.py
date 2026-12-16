"""Solución de la práctica 2: ranking y datos sucios.

Ejecuta las mismas comprobaciones que practica_2.py, con las funciones hechas.

    uv run python 04-funciones/practicas/soluciones/practica_2_resuelta.py
"""

import sys
from pathlib import Path

# La práctica y la solución comparten la lectura del fichero, su carpeta y los precios.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from practica_2 import PRECIOS, leer_ventas  # noqa: E402


def facturado(ventas: list[dict]) -> dict:
    por_producto: dict = {}
    for venta in ventas:
        producto = venta["producto"]
        por_producto[producto] = por_producto.get(producto, 0) + venta["importe"]
    return {producto: round(importe, 2) for producto, importe in por_producto.items()}


def ranking(facturas: dict, n: int) -> list[tuple]:
    return sorted(facturas.items(), key=lambda par: par[1], reverse=True)[:n]


def producto_estrella(facturas: dict) -> tuple:
    return max(facturas.items(), key=lambda par: par[1])


def margen(precio: float, coste: float) -> float:
    return round((precio - coste) / precio * 100, 1)


def precios_limpios(textos: list[str]) -> tuple[list[float], list[str]]:
    validos: list[float] = []
    apartados: list[str] = []
    for texto in textos:
        try:
            validos.append(float(texto))
        except ValueError:
            apartados.append(texto)
    return validos, apartados


if __name__ == "__main__":
    ventas = leer_ventas()
    facturas = facturado(ventas)

    assert len(facturas) == 32, f"Hay 32 productos, no {len(facturas)}"
    assert facturas["Mochila Peñalara 20 L"] == 886.52, "El que más factura"
    assert round(sum(facturas.values()), 2) == 8716.56, "El ranking suma el total"

    assert ranking(facturas, 3) == [
        ("Mochila Peñalara 20 L", 886.52),
        ("Saco Monte Perdido", 524.4),
        ("Tienda Cabrales 4P", 520.2),
    ], "Mira el orden"
    assert producto_estrella(facturas) == ("Mochila Peñalara 20 L", 886.52), "Lo mismo, en una tupla"

    assert margen(129.9, 70.15) == 46.0, "Las botas Aneto"
    assert margen(179.0, 85.92) == 52.0, "La chaqueta Posets"
    assert margen(13.5, 7.02) == 48.0, "Un mapa plegable"

    validos, apartados = precios_limpios(PRECIOS)
    assert validos == [12.95, 69.93, 29.2], "Solo estos tres se pueden leer"
    assert apartados == ["18,90 €", "sin importe", "-"], "Y estos tres no"
    assert round(sum(validos), 2) == 112.08, "La suma de los buenos"
    assert len(validos) + len(apartados) == len(PRECIOS), "Ninguna fila se ha perdido"

    print("Práctica superada: el ranking está ordenado y los datos sucios, apartados")
