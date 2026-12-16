"""Solución de la práctica 2: el texto que llega sucio.

Ejecuta las mismas comprobaciones que practica_2.py, con las funciones hechas.

    uv run python 02-valores-texto-y-decisiones/practicas/soluciones/practica_2_resuelta.py
"""


def limpiar_ciudad(texto: str) -> str:
    return texto.strip().capitalize()


def importe_a_euros(texto: str) -> float:
    limpio = texto.replace("€", "").strip().replace(",", ".")
    return float(limpio)


def euros_texto(importe: float) -> str:
    con_miles = f"{importe:,.2f}"
    return con_miles.replace(",", "X").replace(".", ",").replace("X", ".") + " €"


def linea(producto: str, importe: float) -> str:
    return f"{producto:<24}{euros_texto(importe):>10}"


def porcentaje_texto(parte: float, total: float) -> str:
    return f"{parte / total:.1%}".replace(".", ",")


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
