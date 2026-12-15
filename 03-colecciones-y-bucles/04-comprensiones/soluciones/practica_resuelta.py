"""Solución de la práctica de comprensiones.

Ejecuta la misma comprobación que practica.py, con las cinco funciones hechas.

    uv run python 03-colecciones-y-bucles/04-comprensiones/soluciones/practica_resuelta.py
"""

import sys
from pathlib import Path

# La práctica y la solución comparten la lectura del fichero y su carpeta de datos.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from practica import leer_ventas  # noqa: E402


def importes_de_la_app(ventas: list[dict]) -> list[float]:
    return [venta["importe"] for venta in ventas if venta["canal"] == "App"]


def etiquetas(ventas: list[dict], umbral: float) -> list[str]:
    return ["grande" if venta["importe"] > umbral else "pequeña" for venta in ventas]


def total_por_ciudad(ventas: list[dict]) -> dict:
    por_ciudad = {}
    for venta in ventas:
        ciudad = venta["ciudad"]
        por_ciudad[ciudad] = por_ciudad.get(ciudad, 0) + venta["importe"]
    return por_ciudad


def top_ciudades(ventas: list[dict], n: int) -> list[tuple]:
    por_ciudad = total_por_ciudad(ventas)
    return sorted(por_ciudad.items(), key=lambda par: par[1], reverse=True)[:n]


def precios_de_ropa(ventas: list[dict]) -> dict:
    return {
        venta["producto"]: venta["precio"]
        for venta in ventas
        if venta["categoria"] == "Ropa"
    }


if __name__ == "__main__":
    ventas = leer_ventas()
    assert len(ventas) == 141, "Deberían ser 141 filas"

    app = importes_de_la_app(ventas)
    assert len(app) == 25, f"La app tiene 25 filas, no {len(app)}"
    assert round(sum(app), 2) == 1608.58, "El total de la app no cuadra"

    marcadas = etiquetas(ventas, 100)
    assert len(marcadas) == 141, "Una etiqueta por venta"
    assert marcadas.count("grande") == 26, "Revisa el umbral"

    ciudades = total_por_ciudad(ventas)
    assert len(ciudades) == 10, f"Hay 10 ciudades, no {len(ciudades)}"
    assert round(sum(ciudades.values()), 2) == 8716.56, "Las ciudades no suman el total"

    assert [ciudad for ciudad, _ in top_ciudades(ventas, 3)] == ["Madrid", "Barcelona", "Valencia"]

    ropa = precios_de_ropa(ventas)
    assert len(ropa) == 8, f"Ropa tiene 8 productos distintos, no {len(ropa)}"
    assert ropa["Chaqueta Posets"] == 179.0, "El precio de la chaqueta no es el del catálogo"

    print("Práctica superada: las cinco funciones dan bien")