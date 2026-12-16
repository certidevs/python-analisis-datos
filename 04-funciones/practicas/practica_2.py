"""Práctica 2: ordenar el ranking y no caerse con los datos sucios.

Dos trabajos que suelen ir juntos. El primero es de orden: el ranking de
productos por lo que facturan, con `sorted`, `key` y `lambda`, y el producto con
mejor margen, que se saca del catálogo (`datos/productos.csv`). El segundo es de
control: los importes que llegan de una exportación vienen como texto y algunos no
son números, así que hay que separar los que valen de los que no, sin que el
script se pare.

Ejecuta:

    uv run python 04-funciones/practicas/practica_2.py

La solución está en soluciones/practica_2_resuelta.py.
"""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"

# Importes tal como los deja una exportación: unos con coma y con el euro,
# otros con punto y otros rotos del todo. Solo los de punto se leen.
PRECIOS = ["18,90 €", "12.95", "sin importe", "69.93", "-", "29.20"]


def leer_ventas() -> list[dict]:
    """Devuelve las ventas de la semana, una fila del fichero por diccionario."""
    return pd.read_csv(DATOS / "ventas_semana.csv").to_dict("records")


def facturado(ventas: list[dict]) -> dict:
    """Con un bucle y `get()`: lo facturado por cada producto, redondeado."""
    raise NotImplementedError


def ranking(facturas: dict, n: int) -> list[tuple]:
    """Con `sorted` y `lambda`: las tuplas `(producto, importe)` que más facturan.

    Devuelve una lista de `n` tuplas, de mayor a menor.
    """
    raise NotImplementedError


def producto_estrella(facturas: dict) -> tuple:
    """Con `max` y `key`: la tupla `(producto, importe)` del que más factura."""
    raise NotImplementedError


def margen(precio: float, coste: float) -> float:
    """El margen de un producto, en porcentaje, con un decimal.

    Es lo que queda del precio una vez quitado el coste, sobre el precio.
    """
    raise NotImplementedError


def precios_limpios(textos: list[str]) -> tuple[list[float], list[str]]:
    """Separa los importes que se pueden leer de los que no.

    Devuelve una tupla con dos listas: los números buenos y los textos que no se
    han podido convertir. Usa `try` y `except ValueError` dentro del bucle: un
    texto roto no puede parar el recorrido.
    """
    raise NotImplementedError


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

    # El margen sale del catálogo: precio y coste de cada producto
    assert margen(129.9, 70.15) == 46.0, "Las botas Aneto"
    assert margen(179.0, 85.92) == 52.0, "La chaqueta Posets"
    assert margen(13.5, 7.02) == 48.0, "Un mapa plegable"

    validos, apartados = precios_limpios(PRECIOS)
    assert validos == [12.95, 69.93, 29.2], "Solo estos tres se pueden leer"
    assert apartados == ["18,90 €", "sin importe", "-"], "Y estos tres no"
    assert round(sum(validos), 2) == 112.08, "La suma de los buenos"
    assert len(validos) + len(apartados) == len(PRECIOS), "Ninguna fila se ha perdido"

    print("Práctica superada: el ranking está ordenado y los datos sucios, apartados")
