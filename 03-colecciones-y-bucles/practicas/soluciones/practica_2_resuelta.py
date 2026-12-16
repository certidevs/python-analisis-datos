"""Solución de la práctica 2: ciudades, categorías y productos.

Ejecuta las mismas comprobaciones que practica_2.py, con las funciones hechas.

    uv run python 03-colecciones-y-bucles/practicas/soluciones/practica_2_resuelta.py
"""

import sys
from pathlib import Path

# La práctica y la solución comparten la lectura del fichero y su carpeta.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from practica_2 import leer_ventas  # noqa: E402


def ciudades(ventas: list[dict]) -> set:
    return {venta["ciudad"] for venta in ventas}


def ciudades_de(ventas: list[dict], categoria: str) -> set:
    return {venta["ciudad"] for venta in ventas if venta["categoria"] == categoria}


def ciudades_comunas(ventas: list[dict], categoria_a: str, categoria_b: str) -> set:
    return ciudades_de(ventas, categoria_a) & ciudades_de(ventas, categoria_b)


def pares_producto_precio(ventas: list[dict]) -> set:
    return {(venta["producto"], venta["precio"]) for venta in ventas}


def unidades_por_producto(ventas: list[dict]) -> dict:
    unidades: dict = {}
    for venta in ventas:
        producto = venta["producto"]
        unidades[producto] = unidades.get(producto, 0) + venta["unidades"]
    return unidades


def producto_con_mas_unidades(unidades: dict) -> str:
    estrella = ""
    maximo = -1
    for producto, cantidad in unidades.items():
        if cantidad > maximo:
            estrella, maximo = producto, cantidad
    return estrella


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
