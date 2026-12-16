"""Plantilla de un informe reproducible.

Esta carpeta no es una lección: es un esqueleto para copiar a tu proyecto. Lee el
CSV, calcula unos indicadores, escribe un CSV y un resumen de texto en `informes/`
y los muestra por pantalla. Ejecutado tal cual funciona; cópialo y cambia lo que
marca `# Cambia esto`.

Lo que conviene conservar de la plantilla:

- La carpeta de los datos y la de los resultados separadas: se lee de un sitio y se
  escribe en otro.
- Los cálculos en funciones, cada una con su nombre, para poder comprobarlas.
- El resultado escrito en fichero, no solo en pantalla: eso es lo que se manda.
- Nada escrito a mano: los importes y las fechas salen del fichero, así que el
  informe se puede repetir cuando cambien los datos.

Para ejecutarla desde la carpeta del repositorio:

    uv run python 06-informe-reproducible/plantillas/informe_semana.py
"""

from pathlib import Path

import pandas as pd

# Cambia esto: dónde están tus datos y dónde guardas el resultado.
DATOS = Path(__file__).resolve().parents[2] / "datos"
INFORMES = Path(__file__).resolve().parent / "informes"
FICHERO = "ventas_semana.csv"

# Cambia esto: los indicadores que te pide quien espera el informe.
COLUMNAS = ["categoria", "unidades", "importe"]


def leer(ruta: Path) -> pd.DataFrame:
    """Lee el CSV de ventas y revisa que tenga las columnas que se usan."""
    ventas = pd.read_csv(ruta)
    faltan = [columna for columna in ["pedido_id", "fecha", "canal"] + COLUMNAS if columna not in ventas]
    if faltan:
        raise ValueError(f"Faltan columnas en {ruta.name}: {faltan}")
    return ventas


def indicadores(ventas: pd.DataFrame) -> dict:
    """Los números del informe, en un diccionario."""
    total = ventas["importe"].sum()
    pedidos = ventas["pedido_id"].nunique()
    primera, ultima = ventas["fecha"].min(), ventas["fecha"].max()
    return {
        "total": round(total, 2),
        "pedidos": int(pedidos),
        "por_pedido": round(total / pedidos, 2),
        "ventas": len(ventas),
        "desde": primera,
        "hasta": ultima,
    }


def por_categoria(ventas: pd.DataFrame) -> pd.DataFrame:
    """Una fila por categoría, ordenada por importe."""
    resumen = ventas.groupby("categoria")[COLUMNAS].sum().round(2)
    return resumen.sort_values("importe", ascending=False)


def por_canal(ventas: pd.DataFrame) -> pd.DataFrame:
    """Una fila por canal, con sus pedidos y su importe."""
    resumen = ventas.groupby("canal").agg(pedidos=("pedido_id", "nunique"), importe=("importe", "sum"))
    return resumen["importe"].round(2).sort_values(ascending=False).to_frame()


def escribir_texto(indicadores_: dict, categorias: pd.DataFrame, canales: pd.DataFrame) -> str:
    """El resumen en texto, tal como se manda por correo."""
    lineas = [
        "Informe de ventas de la semana",
        f"Del {indicadores_['desde']} al {indicadores_['hasta']}",
        "",
        f"Total facturado: {indicadores_['total']:.2f} euros",
        f"Pedidos: {indicadores_['pedidos']}",
        f"Importe medio por pedido: {indicadores_['por_pedido']:.2f} euros",
        f"Filas de venta: {indicadores_['ventas']}",
        "",
        "Por categoría",
    ]
    for categoria, fila in categorias.iterrows():
        lineas.append(f"  {categoria:<14}{fila['unidades']:>6.0f} uds.  {fila['importe']:>10.2f} euros")
    lineas += ["", "Por canal"]
    for canal, fila in canales.iterrows():
        lineas.append(f"  {canal:<14}{'':>6}      {fila['importe']:>10.2f} euros")
    return "\n".join(lineas) + "\n"


def main() -> None:
    ventas = leer(DATOS / FICHERO)
    datos = indicadores(ventas)
    categorias = por_categoria(ventas)
    canales = por_canal(ventas)

    INFORMES.mkdir(parents=True, exist_ok=True)
    categorias.to_csv(INFORMES / "ventas_por_categoria.csv", index_label="categoria")
    canales.to_csv(INFORMES / "ventas_por_canal.csv", index_label="canal")

    texto = escribir_texto(datos, categorias, canales)
    (INFORMES / "resumen.txt").write_text(texto, encoding="utf-8")

    print(texto)
    print("Escrito en", INFORMES)


if __name__ == "__main__":
    main()
