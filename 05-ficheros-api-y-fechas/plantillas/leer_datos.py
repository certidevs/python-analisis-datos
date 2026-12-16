"""Utilidades para leer los datos que llegan de fuera.

Cópiala a tu proyecto o impórtala desde el tuyo cuando vayas a leer un CSV que no
controlas: separador distinto, marca invisible al principio, importes escritos
como texto y fechas de dos formatos. Aquí está el mismo código que se usa en las
lecciones de este módulo, reunido en un solo fichero.

Desde tu script:

```python
from leer_datos import fecha_a_date, importe_a_numero, leer_csv

filas = leer_csv("datos/exportacion_pedidos.csv", separador=";", codificacion="utf-8-sig")
importe = importe_a_numero(filas[0]["Importe (EUR)"])
fecha = fecha_a_date(filas[0]["Fecha "])
```

Para ver que funciona, con los datos de este repositorio:

    uv run python 05-ficheros-api-y-fechas/plantillas/leer_datos.py
"""

import csv
import json
from datetime import date, datetime
from pathlib import Path

# La carpeta datos de este repositorio, si ejecutas el fichero desde aquí.
DATOS = Path(__file__).resolve().parents[2] / "datos"


def leer_csv(
    ruta: Path | str,
    separador: str = ",",
    codificacion: str = "utf-8",
) -> list[dict]:
    """Lee un CSV y devuelve una fila por diccionario, con las cabeceras de claves.

    Con `encoding="utf-8-sig"` se quita la marca invisible que llevan algunos CSV
    de Excel en la primera columna, y con `separador=";"` se lee una exportación
    separada por punto y coma.
    """
    with open(ruta, encoding=codificacion, newline="") as fichero:
        return list(csv.DictReader(fichero, delimiter=separador))


def escribir_csv(
    ruta: Path | str,
    filas: list[dict],
    fieldnames: list[str],
    separador: str = ",",
) -> None:
    """Escribe `filas` en `ruta` con esas columnas y ese separador.

    Crea la carpeta de destino si no existe y escribe la cabecera la primera vez.
    """
    destino = Path(ruta)
    destino.parent.mkdir(parents=True, exist_ok=True)
    with open(destino, "w", encoding="utf-8", newline="") as fichero:
        escritor = csv.DictWriter(fichero, fieldnames=fieldnames, delimiter=separador)
        escritor.writeheader()
        escritor.writerows(filas)


def importe_a_numero(texto: str) -> float:
    """Convierte `"1.234,50 €"` en 1234.5 y `"12.95"` en 12.95.

    Quita el símbolo del euro y los espacios. Si el texto lleva coma decimal, la
    coma de los miles era un punto y se cambia de sitio; si no lleva coma, el
    punto ya es decimal.
    """
    limpio = texto.replace("€", "").replace("EUR", "").strip()
    if "," in limpio:
        limpio = limpio.replace(".", "").replace(",", ".")
    return float(limpio)


def fecha_a_date(texto: str, formatos: tuple = ("%d/%m/%Y", "%Y-%m-%d")) -> date:
    """Convierte texto a fecha probando los formatos que le pases.

    Devuelve un `date` sin hora. Si ningún formato encaja, avisa con
    `ValueError` diciendo qué textos ha probado.
    """
    for formato in formatos:
        try:
            return datetime.strptime(texto.strip(), formato).date()
        except ValueError:
            continue
    raise ValueError(f"No es una fecha reconocible: {texto!r} (probé {formatos})")


def leer_json(ruta: Path | str) -> dict | list:
    """Lee un fichero JSON y devuelve lo que hay dentro."""
    with open(ruta, encoding="utf-8") as fichero:
        return json.load(fichero)


def escribir_json(ruta: Path | str, datos) -> None:
    """Escribe `datos` en `ruta` con sangría y sin convertir las tildes en códigos."""
    destino = Path(ruta)
    destino.parent.mkdir(parents=True, exist_ok=True)
    with open(destino, "w", encoding="utf-8") as fichero:
        json.dump(datos, fichero, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    semana = leer_csv(DATOS / "ventas_semana.csv")
    print(f"ventas_semana.csv: {len(semana)} filas")
    print("  primera fila:", semana[0]["producto"], importe_a_numero(str(semana[0]["importe"])))

    exportacion = leer_csv(
        DATOS / "exportacion_pedidos.csv", separador=";", codificacion="utf-8-sig"
    )
    print(f"exportacion_pedidos.csv: {len(exportacion)} filas")
    for fila in exportacion[:3]:
        print(" ", fila["Ciudad"], fila["Importe (EUR)"], "→", importe_a_numero(fila["Importe (EUR)"]))

    fechas = [fecha_a_date(fila["Fecha "]) for fila in exportacion[:3]]
    print("fechas convertidas:", fechas)
