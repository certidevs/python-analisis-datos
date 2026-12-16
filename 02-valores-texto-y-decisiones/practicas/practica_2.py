"""Práctica 2: el texto que llega sucio.

Las exportaciones de la tienda no llegan limpias: las ciudades van en mayúsculas y
con espacios de más, los importes llevan coma y el símbolo del euro, y al
imprimir un resumen los números no se alinean.

Aquí limpias y das formato. Los textos están escritos a mano, copiados de
`datos/exportacion_pedidos.csv`, igual que en las lecciones de este módulo: no
hace falta abrir ningún fichero.

Rellena las funciones donde pone `raise NotImplementedError` y ejecuta:

    uv run python 02-valores-texto-y-decisiones/practicas/practica_2.py

La solución está en soluciones/practica_2_resuelta.py.
"""

from pathlib import Path

DATOS = Path(__file__).resolve().parents[2] / "datos"  # el fichero del que están copiados


def limpiar_ciudad(texto: str) -> str:
    """Quita los espacios de los extremos y deja la ciudad con la primera en mayúscula.

    Con dos métodos encadenados basta. Ten en cuenta que `capitalize()` pone todo
    lo demás en minúsculas: por eso aquí las ciudades son de una sola palabra.
    """
    raise NotImplementedError


def importe_a_euros(texto: str) -> float:
    """Convierte `"18,90 €"` en el número 18.9.

    Quita los espacios, quita el símbolo del euro con `replace`, cambia la coma
    por un punto y pasa a `float`. Si el texto no lleva símbolo, también vale.
    """
    raise NotImplementedError


def euros_texto(importe: float) -> str:
    """Escribe un número como lo leería alguien en España: `"1.234,50 €"`.

    Con `f"{importe:,.2f}"` los miles salen con una coma. Cámbiala por una X,
    pon la coma decimal, devuelve la X por un punto y añade el euro al final.
    """
    raise NotImplementedError


def linea(producto: str, importe: float) -> str:
    """Una línea de resumen: el producto a la izquierda y el importe a la derecha.

    El producto ocupa 24 columnas (`{producto:<24}`) y el importe, ya escrito con
    `euros_texto`, ocupa 10 a la derecha (`{importe:>10}`).
    """
    raise NotImplementedError


def porcentaje_texto(parte: float, total: float) -> str:
    """El peso de una parte sobre un total, con un decimal: `"18,5%"`.

    Divide, formatea con `:.1%` y cambia el punto por una coma.
    """
    raise NotImplementedError


if __name__ == "__main__":
    assert limpiar_ciudad(" VALENCIA ") == "Valencia", "Con espacios y en mayúsculas"
    assert limpiar_ciudad("BILBAO") == "Bilbao", "Sin espacios tampoco"
    assert limpiar_ciudad(" zaragoza") == "Zaragoza", "Por la izquierda"
    assert len(limpiar_ciudad(" MADRID ")) == 6, "Seis letras, ni una más"

    assert importe_a_euros("18,90 €") == 18.9, "Con símbolo y coma"
    assert importe_a_euros("12,95") == 12.95, "Solo con coma"
    assert importe_a_euros(" 13,50 € ") == 13.5, "Con espacios de más"
    assert importe_a_euros("69,93") == 69.93, "Un importe de tres unidades"

    assert euros_texto(18.9) == "18,90 €", "Siempre dos decimales"
    assert euros_texto(1234.5) == "1.234,50 €", "Los miles con punto"
    assert euros_texto(8716.56) == "8.716,56 €", "El total de la semana"

    assert linea("Cantimplora Cinca", 18.9) == "Cantimplora Cinca          18,90 €", "Mira los espacios"
    assert (
        linea("Mochila Peñalara 20 L", 886.52) == "Mochila Peñalara 20 L     886,52 €"
    ), "Mira los espacios"
    assert len(linea("Mapa", 13.5)) == 34, "Todas las líneas miden lo mismo"

    assert porcentaje_texto(1608.58, 8716.56) == "18,5%", "El peso de la app en la semana"
    assert porcentaje_texto(334.09, 8716.56) == "3,8%", "El de la tienda"
    assert porcentaje_texto(50, 50) == "100,0%", "El caso de todo sobre todo"

    print("Práctica superada: el texto llega limpio y alineado")
