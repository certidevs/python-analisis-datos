"""Indicadores de ventas de la tienda Brújula.

Se usa desde el cuaderno modulo.ipynb con `import indicadores` y se comprueba
lanzándolo: `uv run python indicadores.py`.
"""


def importe_venta(unidades: int, precio: float, descuento: float) -> float:
    return unidades * precio * (1 - descuento)


def coste_envio(importe: float, umbral: float = 60.0, tarifa: float = 4.95) -> float:
    if importe >= umbral:
        return 0.0
    return tarifa


if __name__ == "__main__":
    print(importe_venta(2, 25.9, 0.1))
    print(coste_envio(46.62))
