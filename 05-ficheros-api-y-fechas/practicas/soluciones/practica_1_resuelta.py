"""Solución de la práctica 1: inventario y resumen en CSV.

Ejecuta las mismas comprobaciones que practica_1.py, con las funciones hechas.

    uv run python 05-ficheros-api-y-fechas/practicas/soluciones/practica_1_resuelta.py
"""

import csv
import sys
from pathlib import Path

# La práctica y la solución comparten la lectura del fichero y su carpeta.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from practica_1 import DATOS, INFORMES, leer_csv  # noqa: E402


def csv_en(directorio: Path) -> list[Path]:
    return sorted(directorio.glob("*.csv"))


def tamano(ruta: Path) -> int:
    return ruta.stat().st_size


def inventario(directorio: Path) -> list[tuple]:
    return [(ruta.name, tamano(ruta)) for ruta in csv_en(directorio)]


def mas_grande(lista: list[tuple]) -> str:
    pesado = ""
    maximo = -1
    for nombre, bytes_ in lista:
        if bytes_ > maximo:
            pesado, maximo = nombre, bytes_
    return pesado


def importe_por_categoria(filas: list[dict]) -> dict:
    por_categoria: dict = {}
    for fila in filas:
        categoria = fila["categoria"]
        por_categoria[categoria] = por_categoria.get(categoria, 0) + float(fila["importe"])
    return {categoria: round(importe, 2) for categoria, importe in por_categoria.items()}


def escribir_resumen(ruta: Path, por_categoria: dict) -> None:
    ruta.parent.mkdir(parents=True, exist_ok=True)
    with open(ruta, "w", encoding="utf-8", newline="") as fichero:
        escritor = csv.DictWriter(fichero, fieldnames=["categoria", "importe"])
        escritor.writeheader()
        for categoria, importe in por_categoria.items():
            escritor.writerow({"categoria": categoria, "importe": importe})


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
