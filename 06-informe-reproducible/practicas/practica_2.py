"""Práctica 2: comprobar el código que escribe un asistente.

Un asistente propuso esta función para el importe medio por producto:

```python
def importe_medio_por_producto(ventas):
    return ventas["importe"].mean()
```

Con las ventas de la semana da 61.82 y parece razonable. Pero cada producto
aparece en varias filas del fichero, una por cada venta, así que esa media es la
de una fila de venta y no la de un producto. Hay que agrupar antes de promediar,
y además hay que decidir qué se devuelve cuando el `DataFrame` viene vacío.

Escribe la versión correcta y pasa las comprobaciones de abajo, que son el caso
hecho a mano, el total conocido, el caso vacío y el caso límite.

Ejecuta:

    uv run python 06-informe-reproducible/practicas/practica_2.py

La solución está en soluciones/practica_2_resuelta.py.
"""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"


def leer_semana() -> pd.DataFrame:
    """Lee las ventas de la semana. Ya está hecho."""
    return pd.read_csv(DATOS / "ventas_semana.csv")


def importe_medio_por_producto(ventas: pd.DataFrame) -> float:
    """El importe medio de un producto, redondeado a dos decimales.

    Suma primero el importe de cada producto y después calcula la media de esas
    sumas. Si no hay filas, devuelve 0.0 en lugar de fallar.
    """
    raise NotImplementedError


def peso_categoria(ventas: pd.DataFrame, categoria: str) -> float:
    """El porcentaje que aporta esa categoría al total, con dos decimales.

    Si la categoría no está en el fichero o no hay filas, devuelve 0.0.
    """
    raise NotImplementedError


def mejor_categoria(ventas: pd.DataFrame) -> str:
    """El nombre de la categoría que más factura."""
    raise NotImplementedError


if __name__ == "__main__":
    semana = leer_semana()

    # El caso hecho a mano: un producto en dos filas y otro en una
    ejemplo = pd.DataFrame({"producto": ["A", "A", "B"], "importe": [10.0, 20.0, 30.0]})
    assert importe_medio_por_producto(ejemplo) == 30.0, "A suma 30 y B suma 30"

    otro = pd.DataFrame({"producto": ["A", "B", "B"], "importe": [100.0, 5.0, 5.0]})
    assert importe_medio_por_producto(otro) == 55.0, "A suma 100 y B suma 10"
    assert round(otro["importe"].mean(), 2) == 36.67, "Y la media de las filas no es eso"

    # El caso vacío y el caso límite
    sin_filas = semana[semana["importe"] < 0]
    assert len(sin_filas) == 0, "No hay ventas negativas"
    assert importe_medio_por_producto(sin_filas) == 0.0, "Sin filas, cero y no un error"
    assert importe_medio_por_producto(semana.head(0)) == 0.0, "Lo mismo con la tabla vacía"

    # El total conocido, con los datos de verdad
    assert importe_medio_por_producto(semana) == 272.39, "La media de los 32 productos"
    assert round(semana["importe"].mean(), 2) == 61.82, "La media de las 141 filas"

    assert peso_categoria(semana, "Ropa") == 15.35, "El peso de Ropa en la semana"
    assert peso_categoria(semana, "Electrónica") == 6.99, "El de Electrónica"
    assert peso_categoria(semana, "Deportes") == 0.0, "Esa categoría no existe"
    assert peso_categoria(sin_filas, "Ropa") == 0.0, "Y sin filas tampoco"

    assert mejor_categoria(semana) == "Acampada", "La que más facturó esa semana"

    print("Práctica superada: la función corregida pasa las cuatro pruebas")
