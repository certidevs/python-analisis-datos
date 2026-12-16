"""Solución de la práctica 2: trimestres y días de la semana.

Ejecuta las mismas comprobaciones que practica_2.py, con las funciones hechas.

    uv run python 05-ficheros-api-y-fechas/practicas/soluciones/practica_2_resuelta.py
"""

import sys
from pathlib import Path

# La práctica y la solución comparten la lectura del fichero, su carpeta y los días.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from practica_2 import DATOS, DIAS, fecha_de, leer_ventas  # noqa: E402


def trimestre(fila: dict) -> str:
    fecha = fecha_de(fila)
    numero = (fecha.month - 1) // 3 + 1
    return f"{fecha.year}-T{numero}"


def importe_por_trimestre(ventas: list[dict]) -> dict:
    por_trimestre: dict = {}
    for fila in ventas:
        clave = trimestre(fila)
        por_trimestre[clave] = por_trimestre.get(clave, 0) + float(fila["importe"])
    return {clave: round(importe, 2) for clave, importe in por_trimestre.items()}


def mejor_trimestre(por_trimestre: dict) -> str:
    mejor = ""
    maximo = -1
    for clave, importe in por_trimestre.items():
        if importe > maximo:
            mejor, maximo = clave, importe
    return mejor


def importe_por_dia_semana(ventas: list[dict]) -> dict:
    por_dia = {dia: 0.0 for dia in DIAS}
    for fila in ventas:
        nombre = DIAS[fecha_de(fila).weekday()]
        por_dia[nombre] += float(fila["importe"])
    return {dia: round(importe, 2) for dia, importe in por_dia.items()}


def dias_entre(ventas: list[dict]) -> int:
    fechas = [fecha_de(fila) for fila in ventas]
    return (max(fechas) - min(fechas)).days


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
