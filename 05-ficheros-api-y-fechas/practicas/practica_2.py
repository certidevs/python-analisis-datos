"""Práctica 2: los dos años de ventas, por trimestre y por día de la semana.

`datos/ventas.csv` tiene 12.638 ventas desde el 1 de enero de 2024 hasta el 31 de
diciembre de 2025. Con `csv` y `datetime` quieres tres vistas de esos datos: lo
facturado en cada trimestre, cuál fue el mejor y qué día de la semana vende más.

Las fechas de este fichero vienen siempre como `2024-01-01`, así que un solo
formato de `strptime` basta.

Ejecuta:

    uv run python 05-ficheros-api-y-fechas/practicas/practica_2.py

Tarda unos segundos: recorre 12.638 filas varias veces.

La solución está en soluciones/practica_2_resuelta.py.
"""

import csv
from datetime import date, datetime
from pathlib import Path

DATOS = Path(__file__).resolve().parents[2] / "datos"
DIAS = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]


def leer_ventas(ruta: Path) -> list[dict]:
    """Lee el CSV de ventas y devuelve sus filas. Ya está hecho."""
    with open(ruta, encoding="utf-8") as fichero:
        return list(csv.DictReader(fichero))


def fecha_de(fila: dict) -> date:
    """La fecha de esa fila, como un `date` sin hora. Ya está hecho."""
    return datetime.strptime(fila["fecha"], "%Y-%m-%d").date()


def trimestre(fila: dict) -> str:
    """El trimestre de esa venta, escrito `"2024-T1"`, `"2024-T2"`, y así.

    Con `fecha.year` y `fecha.month`: de los meses 1 a 3 sale el T1, del 4 al 6 el
    T2, y así hasta el T4.
    """
    raise NotImplementedError


def importe_por_trimestre(ventas: list[dict]) -> dict:
    """Con un bucle y `get()`: lo facturado en cada trimestre, redondeado."""
    raise NotImplementedError


def mejor_trimestre(por_trimestre: dict) -> str:
    """Con un bucle: el trimestre que más facturó."""
    raise NotImplementedError


def importe_por_dia_semana(ventas: list[dict]) -> dict:
    """Lo facturado cada día de la semana, con los nombres de `DIAS`.

    `fecha.weekday()` devuelve 0 el lunes y 6 el domingo, que es el orden de la
    lista `DIAS` que tienes arriba.
    """
    raise NotImplementedError


def dias_entre(ventas: list[dict]) -> int:
    """Cuántos días pasaron entre la primera y la última venta del fichero."""
    raise NotImplementedError


if __name__ == "__main__":
    ventas = leer_ventas(DATOS / "ventas.csv")
    assert len(ventas) == 12638, f"Hay 12.638 ventas, no {len(ventas)}"

    trimestres = importe_por_trimestre(ventas)
    assert len(trimestres) == 8, f"Hay 8 trimestres, no {len(trimestres)}"
    assert trimestres["2024-T1"] == 80826.87, "El primer trimestre"
    assert trimestres["2025-T3"] == 133743.45, "El mejor, el verano pasado"
    assert round(sum(trimestres.values()), 2) == 866688.47, "Los trimestres suman el total"
    assert mejor_trimestre(trimestres) == "2025-T3", "El mismo de antes"

    por_dia = importe_por_dia_semana(ventas)
    assert len(por_dia) == 7, "Los siete días"
    assert round(sum(por_dia.values()), 2) == 866688.47, "También suman el total"
    assert por_dia["domingo"] == 145522.68, "El domingo manda"
    assert por_dia["lunes"] == 120080.15, "Y el lunes, el mejor laborable"

    assert dias_entre(ventas) == 730, "De enero de 2024 a diciembre de 2025"

    print("Práctica superada: los dos años, por trimestre y por día")
