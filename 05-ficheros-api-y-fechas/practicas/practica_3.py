"""Práctica 3: las opiniones de la tienda, en un JSON listo para otra herramienta.

`datos/opiniones.csv` tiene la puntuación de 1 a 5 que dieron parte de los
pedidos, y `datos/pedidos.csv` dice de qué canal fue cada uno. El resumen que
pide marketing es un JSON con el número de opiniones y la media de cada canal,
para pasarselo a quien mantenga la web.

Los tres ficheros se leen con `csv` y se cruzan por `pedido_id`. El JSON se
escribe con `json.dump` y se vuelve a leer para comprobar que sale igual.

Ejecuta:

    uv run python 05-ficheros-api-y-fechas/practicas/practica_3.py

La solución está en soluciones/practica_3_resuelta.py.
"""

import csv
import json
from pathlib import Path

DATOS = Path(__file__).resolve().parents[2] / "datos"
SALIDA = Path(__file__).resolve().parent / "opiniones_por_canal.json"


def leer_csv(ruta: Path) -> list[dict]:
    """Lee un CSV y devuelve sus filas como diccionarios. Ya está hecho."""
    with open(ruta, encoding="utf-8") as fichero:
        return list(csv.DictReader(fichero))


def cargar_json(ruta: Path) -> dict:
    """Vuelve a leer un JSON que ya está escrito. Ya está hecho."""
    with open(ruta, encoding="utf-8") as fichero:
        return json.load(fichero)


def canal_por_pedido(pedidos: list[dict]) -> dict:
    """Un diccionario de `pedido_id` a canal, para consultar con `[...]`."""
    raise NotImplementedError


def puntuaciones_por_canal(pedidos: list[dict], opiniones: list[dict]) -> dict:
    """Cada canal con la lista de las puntuaciones que tiene.

    Recorre las opiniones, busca su canal en el diccionario que acabas de hacer y
    guarda la puntuación como `int`. Los canales que todavía no tienen ninguna
    opinión no hace falta que aparezcan.
    """
    raise NotImplementedError


def resumen(puntuaciones: dict) -> dict:
    """Un diccionario por canal con dos claves: `opiniones` y `media`.

    `opiniones` es cuántas hay y `media` su media, redondeada a dos decimales.
    """
    raise NotImplementedError


def guardar_json(ruta: Path, datos: dict) -> None:
    """Escribe `datos` en `ruta`, con sangría y sin convertir las tildes en códigos.

    Con `json.dump(datos, fichero, ensure_ascii=False, indent=2)` dentro de un
    `with open(ruta, "w", encoding="utf-8")`.
    """
    raise NotImplementedError


if __name__ == "__main__":
    pedidos = leer_csv(DATOS / "pedidos.csv")
    opiniones = leer_csv(DATOS / "opiniones.csv")
    assert len(pedidos) == 6273, f"Hay 6.273 pedidos, no {len(pedidos)}"
    assert len(opiniones) == 1441, "Y 1.441 opiniones"

    canales = canal_por_pedido(pedidos)
    assert len(canales) == 6273, "Un canal por pedido"
    assert canales[pedidos[0]["pedido_id"]] == pedidos[0]["canal"], "Se consulta bien"

    puntuaciones = puntuaciones_por_canal(pedidos, opiniones)
    assert len(puntuaciones) == 3, f"Hay 3 canales con opiniones, no {len(puntuaciones)}"
    assert len(puntuaciones["Web"]) == 790, "La web es la que más opiniones tiene"
    assert len(puntuaciones["App"]) == 423 and len(puntuaciones["Tienda"]) == 228, "Y estos dos"

    datos = resumen(puntuaciones)
    assert datos["App"]["media"] == 3.99, "La media de la app"
    assert datos["Web"]["media"] == 4.01, "La de la web"
    assert datos["Tienda"]["media"] == 4.04, "La de la tienda"
    assert sum(dato["opiniones"] for dato in datos.values()) == 1441, "Ninguna opinión fuera"

    guardar_json(SALIDA, datos)
    assert SALIDA.exists(), "El fichero no se ha escrito"
    assert cargar_json(SALIDA) == datos, "Al releerlo sale lo mismo"

    print("Práctica superada: las opiniones están por canal en", SALIDA.name)
