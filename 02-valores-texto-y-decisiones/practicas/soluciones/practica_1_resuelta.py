"""Solución de la práctica 1: las franjas de pedido.

Ejecuta las mismas comprobaciones que practica_1.py, con las funciones hechas.

    uv run python 02-valores-texto-y-decisiones/practicas/soluciones/practica_1_resuelta.py
"""

import sys
from pathlib import Path

# La práctica y la solución comparten la carpeta.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

TARIFA_ENVIO = 4.95


def franja(importe: float) -> str:
    if importe < 60:
        return "pequeño"
    if importe < 150:
        return "medio"
    return "grande"


def envio_gratis(canal: str, importe: float) -> bool:
    if canal == "Tienda":
        return True
    return importe >= 60


def descuento_por_importe(importe: float) -> float:
    if importe >= 300:
        return 0.05
    return 0.0


def importe_con_descuento(unidades: int, precio: float, descuento: float) -> float:
    return round(unidades * precio * (1 - descuento), 2)


def total_a_pagar(canal: str, importe: float) -> float:
    if envio_gratis(canal, importe):
        return round(importe, 2)
    return round(importe + TARIFA_ENVIO, 2)


if __name__ == "__main__":
    assert franja(46.62) == "pequeño", "Una botica de 46,62 es pequeño"
    assert franja(59.99) == "pequeño", "59,99 todavía es pequeño"
    assert franja(60) == "medio", "60 ya es medio"
    assert franja(149.99) == "medio", "149,99 sigue siendo medio"
    assert franja(150) == "grande", "150 ya es grande"
    assert franja(153.3) == "grande", "La chaqueta de plumas es grande"

    assert envio_gratis("Tienda", 20) is True, "En la tienda no se paga envío"
    assert envio_gratis("Web", 59.99) is False, "Por internet y por debajo de 60, se paga"
    assert envio_gratis("App", 60) is True, "Desde 60, gratis"
    assert envio_gratis("Web", 153.3) is True, "Ese pedido no paga envío"

    assert descuento_por_importe(289.99) == 0, "Por debajo de 300, nada"
    assert descuento_por_importe(300) == 0.05, "Con 300 exactos ya se aplica"
    assert descuento_por_importe(412.5) == 0.05, "Un pedido grande lleva el 5 %"

    assert importe_con_descuento(2, 25.9, 0.1) == 46.62, "El botiquín con descuento"
    assert importe_con_descuento(3, 29.9, 0.0) == 89.7, "Tres cantimploras, sin descuento"
    assert importe_con_descuento(1, 219.0, 0.3) == 153.3, "La chaqueta de plumas"
    assert importe_con_descuento(5, 13.5, 0.15) == 57.38, "Mapas con un 15 %"

    assert total_a_pagar("Web", 46.62) == 51.57, "Importe más envío"
    assert total_a_pagar("Tienda", 20) == 20, "En la tienda, solo el importe"
    assert total_a_pagar("Web", 153.3) == 153.3, "Ese ya pagaba envío gratis"
    assert total_a_pagar("App", 59.9) == 64.85, "Cinquénticos y nueve con noventa"

    print("Práctica superada: las reglas de la tienda están escritas")
