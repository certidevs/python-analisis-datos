"""Práctica 2: ciudades, categorías y productos, con conjuntos y tuplas.

Otras preguntas de la misma semana, y esta vez con diccionarios, tuplas y
conjuntos:

- En qué ciudades se vendió cada categoría y en cuáles se compran las dos a la
  vez.
- Qué parejas de producto y precio hay en el fichero, sin repetir.
- Qué producto se vendió en más unidades.

La lectura del fichero ya está hecha y devuelve una lista de diccionarios.
Rellena el resto y ejecuta:

    uv run python 03-colecciones-y-bucles/practicas/practica_2.py

La solución está en soluciones/practica_2_resuelta.py.
"""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"


def leer_ventas() -> list[dict]:
    """Devuelve las ventas de la semana, una fila del fichero por diccionario."""
    return pd.read_csv(DATOS / "ventas_semana.csv").to_dict("records")


def ciudades(ventas: list[dict]) -> set:
    """Con una comprensión de conjunto: las ciudades de donde salió alguna venta."""
    raise NotImplementedError


def ciudades_de(ventas: list[dict], categoria: str) -> set:
    """Las ciudades donde se vendió esa categoría, también como conjunto."""
    raise NotImplementedError


def ciudades_comunas(ventas: list[dict], categoria_a: str, categoria_b: str) -> set:
    """Las ciudades donde se compran las dos categorías.

    Con la intersección de los dos conjuntos de `ciudades_de`.
    """
    raise NotImplementedError


def pares_producto_precio(ventas: list[dict]) -> set:
    """Las parejas `(producto, precio)` que aparecen en el fichero, sin repetir.

    Cada producto tiene un solo precio, así que las parejas no se repiten ni
    siquiera si el producto se vende varias veces.
    """
    raise NotImplementedError


def unidades_por_producto(ventas: list[dict]) -> dict:
    """Con un bucle y `get()`: las unidades vendidas de cada producto."""
    raise NotImplementedError


def producto_con_mas_unidades(unidades: dict) -> str:
    """Con un bucle: el nombre del producto con más unidades vendidas."""
    raise NotImplementedError


if __name__ == "__main__":
    ventas = leer_ventas()
    assert len(ventas) == 141, "Deberían ser 141 filas"

    todas = ciudades(ventas)
    assert len(todas) == 10, f"Hay 10 ciudades, no {len(todas)}"
    assert "A Coruña" in todas and "Oviedo" in todas, "Están las dos"

    calzado = ciudades_de(ventas, "Calzado")
    assert len(calzado) == 5, f"Calzado se vendió en 5 ciudades, no {len(calzado)}"
    assert "A Coruña" in calzado, "Ahí sí vendieron botas"

    comunes = ciudades_comunas(ventas, "Ropa", "Calzado")
    assert comunes == {"Barcelona", "Granada", "Madrid", "Valencia"}, "Mira la intersección"
    assert sorted(ciudades_de(ventas, "Ropa") - calzado) == ["Málaga", "Zaragoza"], "Solo Ropa"

    pares = pares_producto_precio(ventas)
    assert len(pares) == 32, f"Hay 32 productos con su precio, no {len(pares)}"
    assert ("Chaqueta Posets", 179.0) in pares, "El precio viene del fichero"

    unidades = unidades_por_producto(ventas)
    assert len(unidades) == 32, "Un dato por producto"
    assert unidades["Mapa plegable Pirineos"] == 20, "Los mapas son los que más"
    assert sum(unidades.values()) == 185, "Las unidades totales de la semana"

    assert producto_con_mas_unidades(unidades) == "Mapa plegable Pirineos", "El mismo de antes"

    print("Práctica superada: ciudades, parejas y producto estrella")
