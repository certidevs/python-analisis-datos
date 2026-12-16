"""Solución de la práctica 3: las opiniones por canal en JSON.

Ejecuta las mismas comprobaciones que practica_3.py, con las funciones hechas.

    uv run python 05-ficheros-api-y-fechas/practicas/soluciones/practica_3_resuelta.py
"""

import json
import sys
from pathlib import Path

# La práctica y la solución comparten la lectura del fichero y su carpeta.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from practica_3 import (  # noqa: E402
    DATOS,
    SALIDA,
    cargar_json,
    guardar_json,
    leer_csv,
)


def canal_por_pedido(pedidos: list[dict]) -> dict:
    return {pedido["pedido_id"]: pedido["canal"] for pedido in pedidos}


def puntuaciones_por_canal(pedidos: list[dict], opiniones: list[dict]) -> dict:
    canales = canal_por_pedido(pedidos)
    puntuaciones: dict = {}
    for opinion in opiniones:
        canal = canales[opinion["pedido_id"]]
        if canal not in puntuaciones:
            puntuaciones[canal] = []
        puntuaciones[canal].append(int(opinion["puntuacion"]))
    return puntuaciones


def resumen(puntuaciones: dict) -> dict:
    return {
        canal: {
            "opiniones": len(puntuaciones_),
            "media": round(sum(puntuaciones_) / len(puntuaciones_), 2),
        }
        for canal, puntuaciones_ in puntuaciones.items()
    }


def guardar_json(ruta: Path, datos: dict) -> None:
    with open(ruta, "w", encoding="utf-8") as fichero:
        json.dump(datos, fichero, ensure_ascii=False, indent=2)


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
