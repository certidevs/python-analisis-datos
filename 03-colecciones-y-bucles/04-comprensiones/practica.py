"""Práctica: las ventas por ciudad y por canal, con comprensiones.

Trabaja con los datos de Brújula que ya has descargado (`datos/ventas_semana.csv`)
y resuelve estas cinco funciones con lo visto hasta la lección de comprensiones:
listas, diccionarios, bucles y comprensiones. Sin pandas más allá de la lectura
del fichero, que es la receta de siempre.

Cada función termina con una comprobación al final del fichero: cuando las cinco
sean correctas, el script se ejecuta entero sin errores.

Rellena el código donde pone `raise NotImplementedError` y ejecuta:

    uv run python 03-colecciones-y-bucles/04-comprensiones/practica.py

La solución está en soluciones/practica_resuelta.py.
"""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"


def leer_ventas() -> list[dict]:
    """Devuelve las ventas de la semana, una fila del fichero por diccionario."""
    return pd.read_csv(DATOS / "ventas_semana.csv").to_dict("records")


def importes_de_la_app(ventas: list[dict]) -> list[float]:
    """Con una comprensión: el importe de cada venta hecha por la app.

    No debe incluir las filas de la web ni de la tienda.
    """
    raise NotImplementedError


def etiquetas(ventas: list[dict], umbral: float) -> list[str]:
    """Con un `if else` al principio de la comprensión: una etiqueta por venta.

    `"grande"` si el importe supera `umbral`, `"pequeña"` si no. La lista tiene
    que tener tantas etiquetas como ventas, no menos.
    """
    raise NotImplementedError


def total_por_ciudad(ventas: list[dict]) -> dict:
    """Con un bucle y `get()`: el importe vendido en cada ciudad.

    Devuelve un diccionario cuya clave es la ciudad y cuyo valor, el importe
    sumado de sus filas.
    """
    raise NotImplementedError


def top_ciudades(ventas: list[dict], n: int) -> list[tuple]:
    """Con `sorted()` y `items()`: las n ciudades que más facturan.

    Devuelve una lista de tuplas `(ciudad, importe)`, de mayor a menor.
    """
    raise NotImplementedError


def precios_de_ropa(ventas: list[dict]) -> dict:
    """Con una comprensión de diccionario: el precio de cada producto de Ropa.

    Si un producto se vende varias veces, su clave se escribe una sola vez.
    """
    raise NotImplementedError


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