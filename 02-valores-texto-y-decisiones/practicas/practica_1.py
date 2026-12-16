"""Práctica 1: las franjas de pedido.

La tienda quiere saber cómo se reparten sus pedidos por tamaño y qué pedidos pagan
envío. Con las reglas de siempre:

- `pequeño` si el importe es de menos de 60 euros.
- `medio` si está entre 60 y 149,99.
- `grande` si llega a 150 o más.
- El envío se paga a partir de 60 euros, salvo en la tienda, que no cobra.
- A partir de 300 euros el pedido lleva un 5 % de descuento.

Los importes de las comprobaciones son ventas reales de `datos/ventas_semana.csv`,
escritas a mano tal como las deja el fichero, igual que en las lecciones de este
módulo. Aquí no hacen falta bucles ni listas: cada caso se comprueba por su cuenta.

Rellena las funciones donde pone `raise NotImplementedError` y ejecuta:

    uv run python 02-valores-texto-y-decisiones/practicas/practica_1.py

La solución está en soluciones/practica_1_resuelta.py.
"""

def franja(importe: float) -> str:
    """Devuelve `"pequeño"`, `"medio"` o `"grande"` según el importe.

    Cuida los bordes: 59,99 es pequeño y 60 ya es medio. Con `elif` y `else`
    basta, no hace falta repetir la comparación de arriba.
    """
    raise NotImplementedError


def envio_gratis(canal: str, importe: float) -> bool:
    """True si ese pedido no paga envío.

    En la tienda nunca se paga. Por internet, a partir de 60 euros. Devuelve un
    `bool` de verdad: `True` o `False`.
    """
    raise NotImplementedError


def descuento_por_importe(importe: float) -> float:
    """El descuento que se le aplica al pedido: 0,05 o 0.

    A partir de 300 euros hay un 5 %. Ojo con el valor del borde: con 300,00
    exactos el descuento ya se aplica.
    """
    raise NotImplementedError


def importe_con_descuento(unidades: int, precio: float, descuento: float) -> float:
    """Importe de una línea: unidades por precio, menos el descuento.

    Redondea una sola vez, al final, con `round(..., 2)`.
    """
    raise NotImplementedError


def total_a_pagar(canal: str, importe: float) -> float:
    """Lo que paga el cliente: el importe y, si toca, el envío de 4,95.

    Pregunta a `envio_gratis` y redondea el resultado a dos decimales.
    """
    raise NotImplementedError


if __name__ == "__main__":
    # Las franjas, con los importes del borde y otros de la semana
    assert franja(46.62) == "pequeño", "Una botica de 46,62 es pequeño"
    assert franja(59.99) == "pequeño", "59,99 todavía es pequeño"
    assert franja(60) == "medio", "60 ya es medio"
    assert franja(149.99) == "medio", "149,99 sigue siendo medio"
    assert franja(150) == "grande", "150 ya es grande"
    assert franja(153.3) == "grande", "La chaqueta de plumas es grande"

    # El envío
    assert envio_gratis("Tienda", 20) is True, "En la tienda no se paga envío"
    assert envio_gratis("Web", 59.99) is False, "Por internet y por debajo de 60, se paga"
    assert envio_gratis("App", 60) is True, "Desde 60, gratis"
    assert envio_gratis("Web", 153.3) is True, "Ese pedido no paga envío"

    # El descuento por importe
    assert descuento_por_importe(289.99) == 0, "Por debajo de 300, nada"
    assert descuento_por_importe(300) == 0.05, "Con 300 exactos ya se aplica"
    assert descuento_por_importe(412.5) == 0.05, "Un pedido grande lleva el 5 %"

    # Los importes, redondeando al final
    assert importe_con_descuento(2, 25.9, 0.1) == 46.62, "El botiquín con descuento"
    assert importe_con_descuento(3, 29.9, 0.0) == 89.7, "Tres cantimploras, sin descuento"
    assert importe_con_descuento(1, 219.0, 0.3) == 153.3, "La chaqueta de plumas"
    assert importe_con_descuento(5, 13.5, 0.15) == 57.38, "Mapas con un 15 %"

    # Lo que paga el cliente
    assert total_a_pagar("Web", 46.62) == 51.57, "Importe más envío"
    assert total_a_pagar("Tienda", 20) == 20, "En la tienda, solo el importe"
    assert total_a_pagar("Web", 153.3) == 153.3, "Ese ya pagaba envío gratis"
    assert total_a_pagar("App", 59.9) == 64.85, "Cinquénticos y nueve con noventa"

    print("Práctica superada: las reglas de la tienda están escritas")
