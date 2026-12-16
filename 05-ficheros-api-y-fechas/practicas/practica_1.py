"""Práctica 1: el inventario de los datos y un resumen escrito en CSV.

Antes de analizar conviene saber qué hay en la carpeta `datos` y cuánto pesa cada
fichero, y al terminar el análisis hay que dejar el resultado escrito en un CSV.
Las dos cosas son de este módulo: rutas con `pathlib` y ficheros con `csv`.

Escribe el resumen por categoría de la semana del 2 al 8 de junio en
`informes/resumen.csv`, dentro de esta carpeta.

Ejecuta:

    uv run python 05-ficheros-api-y-fechas/practicas/practica_1.py

La solución está en soluciones/practica_1_resuelta.py.
"""

import csv
from pathlib import Path

DATOS = Path(__file__).resolve().parents[2] / "datos"
INFORMES = Path(__file__).resolve().parent / "informes"


def leer_csv(ruta: Path) -> list[dict]:
    """Lee un CSV y devuelve sus filas como diccionarios. Ya está hecho."""
    with open(ruta, encoding="utf-8") as fichero:
        return list(csv.DictReader(fichero))


def csv_en(directorio: Path) -> list[Path]:
    """Con `glob` y `sorted`: los ficheros CSV del directorio, en orden."""
    raise NotImplementedError


def tamano(ruta: Path) -> int:
    """Cuántos bytes ocupa ese fichero."""
    raise NotImplementedError


def inventario(directorio: Path) -> list[tuple]:
    """Una tupla `(nombre, tamaño)` por cada CSV del directorio."""
    raise NotImplementedError


def mas_grande(lista: list[tuple]) -> str:
    """Con un bucle: el nombre del fichero que más pesa."""
    raise NotImplementedError


def importe_por_categoria(filas: list[dict]) -> dict:
    """Con un bucle y `get()`: el importe vendido de cada categoría.

    La clave es la categoría y el valor, el importe sumado, redondeado a dos
    decimales.
    """
    raise NotImplementedError


def escribir_resumen(ruta: Path, por_categoria: dict) -> None:
    """Escribe el resumen en `ruta`, con dos columnas: `categoria` e `importe`.

    Tres pasos: crea la carpeta con `mkdir(parents=True, exist_ok=True)`, abre el
    fichero con `with open(ruta, "w", encoding="utf-8", newline="")` y escribe con
    `csv.DictWriter`, que quiere los `fieldnames` y una llamada a `writeheader()`.
    """
    raise NotImplementedError


if __name__ == "__main__":
    ficheros = csv_en(DATOS)
    assert len(ficheros) == 8, f"Hay 8 CSV en datos/, no {len(ficheros)}"
    assert all(f.suffix == ".csv" for f in ficheros), "Solo los CSV"

    lista = inventario(DATOS)
    assert len(lista) == 8, "Una tupla por fichero"
    assert mas_grande(lista) == "ventas.csv", "Los dos años de ventas pesan más"
    assert dict(lista)["productos.csv"] == 1599, "El catálogo es el más pequeño"

    filas = leer_csv(DATOS / "ventas_semana.csv")
    assert len(filas) == 141, "Deberían ser 141 ventas"

    por_categoria = importe_por_categoria(filas)
    assert len(por_categoria) == 6, f"Hay 6 categorías, no {len(por_categoria)}"
    assert por_categoria["Acampada"] == 2065.85, "Acampada es la que más"
    assert round(sum(por_categoria.values()), 2) == 8716.56, "Las categorías suman el total"

    destino = INFORMES / "resumen.csv"
    escribir_resumen(destino, por_categoria)
    assert destino.exists(), "El fichero no se ha escrito"

    leidas = leer_csv(destino)
    assert len(leidas) == 6, "Una fila por categoría"
    assert {fila["categoria"] for fila in leidas} == set(por_categoria), "Las mismas claves"
    assert list(leidas[0]) == ["categoria", "importe"], "Las dos columnas, en ese orden"

    print("Práctica superada: el inventario está hecho y el resumen escrito")
